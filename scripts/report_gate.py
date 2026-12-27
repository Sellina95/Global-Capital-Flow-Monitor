"""Decide whether today's daily report should be built, and record why not.

The report itself is still protected by the guard in fetch_macro_data.py.
This gate runs first so that a late data day ends with a notice on the live
page and another attempt later, instead of only a failed run.

States
  RUN        previous US session is ready, build the report
  DONE       today's report already exists, never recompute it on a retry
  TOO_EARLY  the previous US session has not closed yet (late cron after midnight KST)
  HOLIDAY    the previous weekday was a US market holiday, no new data will come
  LATE       the market was open but closing data is not available yet
"""
from __future__ import annotations

import argparse
import json
import os
from datetime import date
from pathlib import Path

import pandas as pd
from pandas.tseries.holiday import (
    AbstractHolidayCalendar,
    GoodFriday,
    Holiday,
    USLaborDay,
    USMartinLutherKingJr,
    USMemorialDay,
    USPresidentsDay,
    USThanksgivingDay,
    nearest_workday,
    sunday_to_monday,
)

ROOT = Path(__file__).resolve().parents[1]
REPORTS_DIR = ROOT / "reports"
STATUS_PATH = ROOT / "data" / "report_status.json"
CLOSE_BUFFER = pd.Timedelta(hours=1)


class NyseHolidays(AbstractHolidayCalendar):
    """Regular full-day NYSE closures. One-off closures show up as LATE."""

    rules = [
        # NYSE does not move a Saturday New Year's Day to Friday.
        Holiday("New Year", month=1, day=1, observance=sunday_to_monday),
        USMartinLutherKingJr,
        USPresidentsDay,
        GoodFriday,
        USMemorialDay,
        Holiday("Juneteenth", month=6, day=19, start_date="2022-01-01", observance=nearest_workday),
        Holiday("Independence Day", month=7, day=4, observance=nearest_workday),
        USLaborDay,
        USThanksgivingDay,
        Holiday("Christmas", month=12, day=25, observance=nearest_workday),
    ]


def expected_market_date(now_kst: pd.Timestamp) -> date:
    """Same rule as fetch_macro_data._expected_market_date_kst."""
    return (now_kst.normalize() - pd.tseries.offsets.BDay(1)).date()


def is_market_holiday(day: date) -> bool:
    return len(NyseHolidays().holidays(start=str(day), end=str(day))) > 0


def session_closed(now_kst: pd.Timestamp, market_date: date) -> bool:
    close = pd.Timestamp(f"{market_date} 16:00", tz="America/New_York")
    return now_kst >= close + CLOSE_BUFFER


def probe_closing_data(market_date: date) -> tuple[bool, list[str]]:
    """Ask the production fetcher, limited to the tickers its guard counts.

    Returns its own ready verdict and the names without data for market_date.
    """
    from scripts import fetch_macro_data as fetcher

    fetcher.INDICATORS = {
        name: ticker
        for name, ticker in fetcher.INDICATORS.items()
        if name in fetcher.MARKET_DATE_KEYS
    }
    _, ready_date = fetcher.fetch_macro_data()
    missing = [
        name
        for name in fetcher.INDICATORS
        if fetcher.latest_market_dates.get(name) != str(market_date)
    ]
    return ready_date is not None, missing


def report_exists(report_date: str) -> bool:
    return (REPORTS_DIR / f"daily_report_{report_date}.md").exists()


def decide(
    now_kst: pd.Timestamp, manual: bool, probe=probe_closing_data
) -> tuple[str, list[str]]:
    market_date = expected_market_date(now_kst)
    # A person pressing "Run workflow" may rebuild a finished day, as before.
    if not manual and report_exists(now_kst.strftime("%Y-%m-%d")):
        return "DONE", []
    if not session_closed(now_kst, market_date):
        return "TOO_EARLY", []
    if is_market_holiday(market_date):
        return "HOLIDAY", []
    ready, missing = probe(market_date)
    return ("RUN" if ready else "LATE"), missing


def write_status(now_kst: pd.Timestamp, state: str, missing: list[str]) -> None:
    status = {
        "report_date": now_kst.strftime("%Y-%m-%d"),
        "expected_data_date": str(expected_market_date(now_kst)),
        "state": state,
        "missing": missing,
        "checked_at_kst": now_kst.strftime("%Y-%m-%d %H:%M"),
    }
    STATUS_PATH.write_text(json.dumps(status, indent=2) + "\n", encoding="utf-8")
    print(f"[REPORT GATE] wrote {STATUS_PATH.name}: {status}")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=["decide", "notice", "notice-if-missing"])
    parser.add_argument("--manual", action="store_true")
    parser.add_argument("--state", choices=["LATE", "HOLIDAY"], default="LATE")
    parser.add_argument("--missing", default="", help="comma separated indicator names")
    args = parser.parse_args()
    now_kst = pd.Timestamp.now(tz="Asia/Seoul")

    if args.command == "decide":
        state, missing = decide(now_kst, args.manual)
        print(f"[REPORT GATE] now_kst={now_kst} state={state} missing={missing}")
        if os.getenv("GITHUB_OUTPUT"):
            with open(os.environ["GITHUB_OUTPUT"], "a", encoding="utf-8") as handle:
                handle.write(f"state={state}\nmissing={','.join(missing)}\n")
    elif args.command == "notice" or not report_exists(now_kst.strftime("%Y-%m-%d")):
        write_status(now_kst, args.state, [m for m in args.missing.split(",") if m])


if __name__ == "__main__":
    main()
