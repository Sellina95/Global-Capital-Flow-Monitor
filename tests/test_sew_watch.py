import json
import sys
import tempfile
import unittest
from datetime import date
from pathlib import Path
from unittest import mock

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from scripts import sew_watch


def utc(text):
    return pd.Timestamp(text, tz="UTC")


def moves(**sizes):
    return {name: {"price": 100.0, "pct": size / 2, "size": size} for name, size in sizes.items()}


CALM = moves(SPY=0.1, QQQ=0.2, VIX=-0.3, HYG=0.1, DXY=0.0, WTI=0.5)
SHOCK = moves(SPY=-2.5, QQQ=-2.8, VIX=3.0, HYG=-2.2, DXY=0.3, WTI=0.5)
SEVERE = moves(SPY=-4.5, QQQ=-4.8, VIX=6.0, HYG=-4.2, DXY=0.3, WTI=0.5)


class RulesTest(unittest.TestCase):
    def test_shock_needs_three_groups_and_a_bad_direction(self):
        self.assertEqual(sew_watch.shock_level(CALM), 0)
        self.assertEqual(sew_watch.shock_level(SHOCK), 1)
        self.assertEqual(sew_watch.shock_level(SEVERE), 2)
        # SPY and QQQ are one group, so this is only stocks and VIX.
        self.assertEqual(sew_watch.shock_level(moves(SPY=-3, QQQ=-3, VIX=3, HYG=-1, DXY=0, WTI=0)), 0)
        # The 2026-12-18 mail: a rally is not a shock.
        self.assertEqual(sew_watch.shock_level(moves(SPY=3.2, QQQ=3.3, VIX=-3, HYG=3, DXY=2.3, WTI=-2.4)), 0)

    def test_large_spy_fall_is_enough_on_its_own(self):
        fall = moves(SPY=-1.2, QQQ=-1.0, VIX=1.5, HYG=-1.0, DXY=0, WTI=0)
        fall["SPY"]["pct"] = -2.9
        self.assertEqual(sew_watch.shock_level(fall), 0)
        fall["SPY"]["pct"] = -3.0
        self.assertEqual(sew_watch.shock_level(fall), 1)
        self.assertEqual(sew_watch.shock_level({"SPY": fall["SPY"]}), 1)

    def test_drop_steps_and_rearm(self):
        self.assertEqual(sew_watch.drop_step(-4.9, 0), 0)
        self.assertEqual(sew_watch.drop_step(-5.0, 0), 1)
        self.assertEqual(sew_watch.drop_step(-21, 1), 3)
        self.assertEqual(sew_watch.drop_step(-3, 2), 2)
        self.assertEqual(sew_watch.drop_step(-1.9, 2), 0)

    def test_credit_alarm_does_not_repeat_until_calm(self):
        self.assertEqual(sew_watch.credit_level(pd.Series([3.5, 3.5, 3.5, 3.5, 3.5, 3.6]), 0), 0)
        self.assertEqual(sew_watch.credit_level(pd.Series([3.9, 3.9, 3.9, 3.9, 3.9, 4.1]), 0), 1)
        self.assertEqual(sew_watch.credit_level(pd.Series([4.2, 4.1, 4.1, 4.0, 3.9, 3.8]), 1), 1)
        self.assertEqual(sew_watch.credit_level(pd.Series([4.0, 3.9, 3.9, 3.8, 3.8, 3.7]), 1), 0)
        self.assertEqual(sew_watch.credit_level(pd.Series([3.23, 3.3, 3.4, 3.5, 3.52, 3.76]), 0), 1)
        self.assertEqual(sew_watch.credit_level(pd.Series([5.0, 5.2, 5.4, 5.6, 5.9, 6.1]), 1), 2)

    def test_position_alarm_does_not_repeat_until_calm(self):
        self.assertEqual(sew_watch.position_level(pd.Series([1.9, 2.0, 2.13]), 0), 1)
        self.assertEqual(sew_watch.position_level(pd.Series([2.1, 2.0, 1.8]), 1), 1)
        self.assertEqual(sew_watch.position_level(pd.Series([1.6, 1.5, 1.4]), 1), 0)
        self.assertEqual(sew_watch.position_level(pd.Series([-1.9, -2.0, -2.2]), 0), 1)

    def test_session_hours(self):
        def closes(day):
            bounds = sew_watch.session_bounds(day)
            return bounds and bounds[1].strftime("%H:%M")

        self.assertEqual(closes(date(2026, 12, 28)), "16:00")
        self.assertEqual(closes(date(2026, 12, 24)), "13:00")
        self.assertEqual(closes(date(2026, 11, 27)), "13:00")
        self.assertIsNone(closes(date(2026, 12, 25)))
        self.assertIsNone(closes(date(2026, 12, 27)))

    def test_watch_window(self):
        self.assertFalse(sew_watch.needs_watch(utc("2026-12-28 06:00")))
        self.assertTrue(sew_watch.needs_watch(utc("2026-12-28 07:00")))
        self.assertTrue(sew_watch.needs_watch(utc("2026-12-28 20:30")))
        self.assertFalse(sew_watch.needs_watch(utc("2026-12-28 21:00")))
        # Summer time: the US opens at 13:30 UTC.
        self.assertTrue(sew_watch.needs_watch(utc("2026-07-01 05:30")))


class PricesTest(unittest.TestCase):
    def fetch(self, now, last_bar):
        names = list(sew_watch.TICKERS.values())
        days = pd.bdate_range(end="2026-12-28", periods=300)
        steps = [100 * (1.01 if i % 2 else 1.0) for i in range(299)] + [50.0]
        daily = pd.concat({"Close": pd.DataFrame({n: steps for n in names}, index=days)}, axis=1)
        live = pd.concat({"Close": pd.DataFrame({n: [95.0] for n in names}, index=[utc(last_bar)])}, axis=1)
        with mock.patch.object(sew_watch.yf, "download", side_effect=[daily, live]):
            return sew_watch.fetch_moves(utc(now))

    def test_moves_use_yesterdays_close_not_todays_row(self):
        result = self.fetch("2026-12-28 15:00", "2026-12-28 14:55")
        self.assertEqual(len(result), 6)
        self.assertAlmostEqual(result["SPY"]["pct"], -5.0)
        self.assertLess(result["SPY"]["size"], -4)
        # The high is 101, not today's own row.
        self.assertAlmostEqual(result["SPY"]["from_high"], (95 / 101 - 1) * 100)

    def test_old_prices_are_ignored(self):
        self.assertEqual(self.fetch("2026-12-28 15:00", "2026-12-28 14:20"), {})
        self.assertEqual(self.fetch("2026-12-28 15:00", "2026-12-24 17:55"), {})


class WatchTest(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.folder = Path(folder.name)
        self.mails = []
        self.mail_works = True
        sew_watch.unsent.clear()
        for name, value in {
            "STATE_PATH": self.folder / "state.json",
            "ALERTS_LOG": self.folder / "alerts.log",
            "EVENTS_LOG": self.folder / "events.log",
            "publish": mock.Mock(return_value=True),
            "send_email": self.send,
        }.items():
            patcher = mock.patch.object(sew_watch, name, value)
            patcher.start()
            self.addCleanup(patcher.stop)

    def send(self, subject, body):
        if self.mail_works:
            self.mails.append(subject)
        return self.mail_works

    def run_watch(self, begin, prices, budget=330):
        self.now = utc(begin)

        def sleep(seconds):
            self.now += pd.Timedelta(seconds=seconds)

        with mock.patch.object(sew_watch, "fetch_moves", prices):
            sew_watch.watch(budget, clock=lambda: self.now, sleep=sleep)

    def test_quiet_day_sends_nothing_and_checks_every_five_minutes(self):
        for begin in ("2026-12-28 08:00", "2026-12-28 13:31", "2026-12-28 19:02"):
            self.run_watch(begin, lambda now: CALM)
        self.assertEqual(self.mails, [])
        state = json.loads((self.folder / "state.json").read_text())
        self.assertGreaterEqual(state["checks"], 75)
        self.assertEqual((self.folder / "alerts.log").read_text().count("SESSION_END"), 1)

    def test_one_mail_per_level_across_jobs(self):
        def prices(now):
            return SEVERE if now > utc("2026-12-28 20:00") else SHOCK

        self.run_watch("2026-12-28 13:31", prices)
        self.run_watch("2026-12-28 19:02", prices)
        self.assertEqual(len(self.mails), 2)
        self.assertEqual((self.folder / "events.log").read_text().count("DEADMAN | TRIGGERED"), 2)

    def test_next_day_is_armed_again(self):
        self.run_watch("2026-12-28 20:00", lambda now: SHOCK)
        self.run_watch("2026-12-29 20:00", lambda now: SHOCK)
        self.assertEqual(len(self.mails), 2)

    def events(self):
        path = self.folder / "events.log"
        return [line.split(" | ")[3:5] for line in path.read_text().splitlines()] if path.exists() else []

    def test_alarm_is_cleared_when_the_next_session_opens(self):
        self.run_watch("2026-12-28 20:00", lambda now: SHOCK)
        self.assertEqual(self.events(), [["TRIGGERED", "CROSS_ASSET_SHOCK"]])
        # A job that ends before the open must leave the alarm on the page.
        self.run_watch("2026-12-29 07:00", lambda now: CALM)
        self.assertEqual(len(self.events()), 1)
        self.run_watch("2026-12-29 12:31", lambda now: CALM)
        self.run_watch("2026-12-29 18:02", lambda now: CALM)
        self.run_watch("2026-12-30 20:00", lambda now: CALM)
        self.assertEqual(self.events()[1:], [["CLEARED", "NORMAL"]])

    def test_plain_drop_shares_the_daily_cap(self):
        fall = moves(SPY=-1.2, QQQ=-1.0, VIX=1.5, HYG=-1.0, DXY=0, WTI=0)
        fall["SPY"]["pct"] = -3.6
        self.run_watch("2026-12-28 19:00", lambda now: SHOCK if now > utc("2026-12-28 20:00") else fall)
        self.assertEqual(len(self.mails), 1)
        self.assertEqual(self.events(), [["TRIGGERED", "SPY_PLAIN_DROP"]])

    def at(self, from_high):
        prices = {name: dict(move) for name, move in CALM.items()}
        prices["SPY"]["from_high"] = from_high
        return lambda now: prices

    def test_drop_starts_silently_then_mails_once_per_step(self):
        self.run_watch("2026-12-28 20:00", self.at(-5.2))
        self.assertEqual(self.mails, [])
        # Later jobs and sessions keep the step.
        for begin, high, count in (
            ("2026-12-28 20:30", -5.5, 0),
            ("2026-12-29 14:35", -10.1, 1),
            ("2026-12-29 20:06", -10.4, 1),
            ("2026-12-30 20:00", -4.0, 1),
            ("2026-12-31 20:00", -10.5, 1),
            ("2027-01-04 20:00", -1.0, 1),
            ("2027-01-05 20:00", -5.1, 2),
        ):
            self.run_watch(begin, self.at(high))
            self.assertEqual(len(self.mails), count, begin)

    def test_failed_drop_mail_is_tried_again(self):
        self.run_watch("2026-12-28 20:30", self.at(-1.0))
        self.mail_works = False
        self.run_watch("2026-12-29 20:30", self.at(-6.0))
        self.mail_works = True
        self.run_watch("2026-12-30 20:30", self.at(-6.0))
        self.assertEqual(len(self.mails), 1)

    def test_failed_mail_is_tried_again(self):
        self.mail_works = False

        def prices(now):
            self.mail_works = now > utc("2026-12-28 20:30")
            return SHOCK

        self.run_watch("2026-12-28 20:00", prices)
        self.assertEqual(len(self.mails), 1)

    def test_missing_prices_mail_once(self):
        self.run_watch("2026-12-28 15:00", lambda now: {})
        self.assertEqual(len(self.mails), 1)
        self.assertIn("시세", self.mails[0])

    def test_download_error_does_not_stop_the_watch(self):
        self.run_watch("2026-12-28 20:00", mock.Mock(side_effect=ValueError("x")))
        self.assertIn("SESSION_END", (self.folder / "alerts.log").read_text())

    def test_first_start_mails_once_and_current_data_is_calm(self):
        with mock.patch.object(sew_watch, "another_run_is_active", return_value=False):
            self.assertTrue(sew_watch.start(utc("2026-12-28 14:00")))
            sew_watch.start(utc("2026-12-28 22:00"))
        self.assertEqual([m for m in self.mails if "켜졌습니다" in m], ["✅ [SEW] 새 차단기가 켜졌습니다"])


if __name__ == "__main__":
    unittest.main()
