"""
생존 우선 규칙(survival_policy.py)의 그림자 기록. 실제 포트폴리오, 거래 기록, 메일을 바꾸지 않는다.

- 리포트가 만들어질 때 그날의 입력 한 줄을 INPUT_PATH에 남긴다 (record_input).
- 장이 끝난 뒤 main()이 기록 전체를 처음부터 다시 계산해 OUTPUT_PATH에 쓴다.
"""
from __future__ import annotations

import json
import os
import sys
from pathlib import Path
from typing import Any, Dict, List, Mapping, Optional

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from portfolio.survival_policy import DailyInput, run

INPUT_PATH = "data/survival_shadow_inputs.csv"
OUTPUT_PATH = "data/survival_shadow_log.csv"
RATE_PATH = "data/fred_macro_sctorallo.csv"


def _write_csv(df: pd.DataFrame, path: str) -> None:
    tmp = f"{path}.tmp"
    df.to_csv(tmp, index=False)
    os.replace(tmp, path)


def record_input(market_data: Mapping[str, Any], date: str, path: str = INPUT_PATH) -> None:
    """date는 리포트 데이터의 기준일. 같은 날짜로 다시 실행하면 그 줄을 바꾼다."""
    exposure = float(market_data["F15_EXPOSURE_BEFORE_DEADMAN"])
    geo = market_data.get("GEO_OVERLAY") or {}
    exposure += float(geo.get("exposure_delta") or 0)
    allocation = market_data.get("PM_FINAL_ALLOCATION") or {}
    row = {
        "date": date,
        "exposure": round(max(0.0, min(100.0, exposure)), 2),
        "danger": int(bool(market_data["FILTER15_PREV_DEADMAN"])),
        "mix": json.dumps(allocation.get("etf_weights") or {}, sort_keys=True),
    }
    old = pd.read_csv(path) if os.path.exists(path) else pd.DataFrame(columns=list(row))
    df = pd.concat([old[old["date"] != date], pd.DataFrame([row])], ignore_index=True)
    _write_csv(df.sort_values("date"), path)


def align_to_sessions(inputs: pd.DataFrame, sessions: List[str]) -> List[DailyInput]:
    """
    거래일 d에는 d보다 앞선 기준일의 최신 입력만 쓴다.
    그래서 주말과 휴일에 만든 리포트는 단계 계산을 하루 더 진행시키지 않는다.
    """
    rows = inputs.sort_values("date").to_dict("records")
    out: List[DailyInput] = []
    i = -1
    for day in sessions:
        while i + 1 < len(rows) and rows[i + 1]["date"] < day:
            i += 1
        if i >= 0:
            row = rows[i]
            out.append(DailyInput(day, float(row["exposure"]), bool(row["danger"]), json.loads(row["mix"])))
    return out


def cash_returns(sessions: List[str], path: str = RATE_PATH) -> Dict[str, float]:
    """전 거래일까지 알려진 2년 국채 금리로 계산한 하루 이자. 자료가 없으면 0."""
    if not os.path.exists(path):
        return {}
    df = pd.read_csv(path, encoding="utf-8-sig")
    rate = pd.to_numeric(df["DGS2"], errors="coerce")
    rate.index = pd.to_datetime(df["date"], errors="coerce")
    rate = rate[rate.index.notna()].dropna().sort_index()
    rate = rate[~rate.index.duplicated(keep="last")]
    if rate.empty:
        return {}
    days = pd.to_datetime(pd.Series(sessions))
    known = rate.reindex(days, method="ffill").shift(1).fillna(0.0)
    gaps = days.diff().dt.days.fillna(0).to_numpy()
    return dict(zip(sessions, known.to_numpy() / 100 * gaps / 365))


def build_log(
    inputs: pd.DataFrame, closes: Mapping[str, pd.Series], rates: Optional[Mapping[str, float]] = None
) -> pd.DataFrame:
    spy = closes["SPY"].dropna()
    sessions = list(spy.index.strftime("%Y-%m-%d"))
    returns = {}
    for ticker, close in closes.items():
        # 가격이 빠진 날을 0%로 채우지 않는다. 그 ETF를 들고 있던 날이면 run()이 멈춘다.
        change = close.reindex(spy.index).pct_change(fill_method=None).dropna()
        returns[ticker] = dict(zip(change.index.strftime("%Y-%m-%d"), change))
    rows = run(align_to_sessions(inputs, sessions), returns, rates)
    for row in rows:
        row["weights"] = json.dumps(row["weights"], sort_keys=True)
        row["danger"] = int(row["danger"])
        for key in ("day_cost", "nav", "drawdown"):
            row[key] = round(row[key], 8)
    return pd.DataFrame(rows)


def main() -> None:
    from portfolio.calc_portfolio_return import drop_open_session, fetch_closes

    if not os.path.exists(INPUT_PATH):
        print("[SURVIVAL SHADOW] no inputs yet")
        return
    inputs = pd.read_csv(INPUT_PATH)
    tickers = sorted({"SPY"}.union(*(json.loads(m) for m in inputs["mix"])))
    start = (pd.to_datetime(inputs["date"]).min() - pd.Timedelta(days=15)).strftime("%Y-%m-%d")
    end = pd.Timestamp.now(tz="America/New_York").strftime("%Y-%m-%d")
    closes = {}
    for ticker in tickers:
        close = fetch_closes(ticker, start, end)
        if close is None:
            print(f"[SURVIVAL SHADOW] no prices for {ticker}; log left as it was")
            return
        closes[ticker] = drop_open_session(close)
    sessions = list(closes["SPY"].dropna().index.strftime("%Y-%m-%d"))
    log = build_log(inputs, closes, cash_returns(sessions))
    if log.empty:
        print("[SURVIVAL SHADOW] no trading day after the first input yet")
        return
    _write_csv(log, OUTPUT_PATH)
    print("[SURVIVAL SHADOW]", log.iloc[-1].to_dict())


if __name__ == "__main__":
    main()
