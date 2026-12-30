import json
import subprocess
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
        self.coverage_mails = []
        self.mail_works = True
        sew_watch.unsent.clear()
        for name, value in {
            "STATE_PATH": self.folder / "state.json",
            "CONTEXT_STATE_PATH": self.folder / "context.json",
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
            (self.coverage_mails if "충분하지" in subject else self.mails).append(subject)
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
        self.assertEqual(self.mails + self.coverage_mails, [])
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

    def test_a_short_shock_is_recorded_and_mailed_late_when_mail_was_down(self):
        def prices(now):
            self.mail_works = now > utc("2026-12-28 20:30")
            return SHOCK if now < utc("2026-12-28 20:08") else CALM

        self.run_watch("2026-12-28 20:00", prices)
        self.assertEqual(self.events()[0][0], "TRIGGERED")
        self.assertEqual(len(self.mails), 1)
        self.assertIn("MAIL_SENT", (self.folder / "alerts.log").read_text())
        self.assertEqual(json.loads((self.folder / "state.json").read_text())["pending"], [])

    def test_a_mail_that_never_went_out_waits_for_the_next_run(self):
        self.mail_works = False
        self.run_watch("2026-12-28 20:00", lambda now: SHOCK)
        self.assertEqual(self.mails, [])
        self.mail_works = True
        self.run_watch("2026-12-28 23:00", lambda now: CALM)
        self.assertEqual(len(self.mails), 1)

    def test_unreadable_credit_and_positioning_mail_once_and_keep_the_levels(self):
        (self.folder / "context.json").write_text(
            json.dumps({"credit_level": 1, "position_level": 1, "started": True}))
        broken = self.folder / "missing.csv"
        for content in (None, "", "date,HY_OAS,SP500_POS_Z\n", "date,other\n1,2\n"):
            if content is not None:
                broken.write_text(content)
            with mock.patch.multiple(sew_watch, CREDIT_CSV=broken, CONTEXT_CSV=broken):
                self.assertTrue(sew_watch.start(utc("2026-12-28 14:00")))
        self.assertEqual(len(self.mails), 1)
        for name in ("신용 (HY_OAS)", "쏠림 (SP500_POS_Z)"):
            self.assertIn(name, self.mails[0])
        log = (self.folder / "alerts.log").read_text()
        self.assertEqual(log.count("DATA_UNAVAILABLE | HY_OAS in missing.csv: no usable values; SP500_POS_Z in"), 1)
        state = json.loads((self.folder / "context.json").read_text())
        self.assertEqual((state["credit_level"], state["position_level"]), (1, 1))

    def log(self):
        path = self.folder / "alerts.log"
        return path.read_text() if path.exists() else ""

    def test_only_the_missing_data_is_named_every_day_until_it_is_back(self):
        good, bad = self.folder / "good.csv", self.folder / "bad.csv"
        good.write_text("date,HY_OAS,SP500_POS_Z\n" + "2026-12-24,3.5,0.4\n" * 7)
        bad.write_text("date,HY_OAS,SP500_POS_Z\n" + "2026-12-01,3.5,0.4\n" * 7 + "2026-12-28,,\n")
        (self.folder / "context.json").write_text(json.dumps({"started": True}))
        for time, credit in (("28 02:00", bad), ("28 08:00", bad), ("29 02:00", bad), ("29 08:00", good), ("29 09:00", good)):
            with mock.patch.multiple(sew_watch, CREDIT_CSV=credit, CONTEXT_CSV=good):
                sew_watch.start(utc(f"2026-12-{time}"))
        self.assertEqual(self.mails, ["⚠️ [SEW] 데이터 없음: 신용 (HY_OAS)"] * 2)
        self.assertEqual(self.log().count("HY_OAS in bad.csv: last value is from 2026-12-01"), 2)
        self.assertEqual(self.log().count("DATA_RESTORED"), 1)
        self.assertNotIn("SP500_POS_Z", self.log())

    def test_changing_gaps_mail_each_name_once_a_day(self):
        now, known = utc("2026-12-28 02:00"), sew_watch.load_context_state()
        credit, position = {"신용 (HY_OAS)": "a"}, {"쏠림 (SP500_POS_Z)": "b"}
        for missing in (credit, {}, credit, {**credit, **position}, credit, {}, position):
            sew_watch.report_missing_data(now, known, missing)
        self.assertEqual([mail[0] for mail in known["pending"]], [
            "⚠️ [SEW] 데이터 없음: 신용 (HY_OAS)", "⚠️ [SEW] 데이터 없음: 신용 (HY_OAS), 쏠림 (SP500_POS_Z)"])
        self.assertEqual(self.log().count("DATA_UNAVAILABLE"), 5)
        self.assertEqual(self.log().count("DATA_RESTORED"), 3)
        self.assertIn("DATA_RESTORED | SP500_POS_Z\n", self.log())
        # Four days without mail leave one copy, not four.
        known = sew_watch.load_context_state()
        for day in range(4):
            sew_watch.report_missing_data(now + pd.Timedelta(days=day), known, credit)
        self.assertEqual(len(known["pending"]), 1)

    def test_dates_with_a_time_zone_do_not_stop_the_start(self):
        for last, usable in (("2026-12-28T00:00:00Z", True), ("2026-12-28 00:00:00+09:00", True), ("nonsense", False)):
            values = pd.Series([1.0], index=[last])
            self.assertEqual(sew_watch.unavailable(utc("2026-12-29 02:00"), values, 1) == "", usable)

    def test_missing_data_is_recorded_when_mail_is_down(self):
        self.mail_works = False
        empty = self.folder / "empty.csv"
        empty.write_text("")
        with mock.patch.multiple(sew_watch, CREDIT_CSV=empty, CONTEXT_CSV=empty):
            sew_watch.start(utc("2026-12-28 02:00"))
        self.assertIn("DATA_UNAVAILABLE", self.log())
        self.mail_works = True
        with mock.patch.multiple(sew_watch, CREDIT_CSV=empty, CONTEXT_CSV=empty):
            sew_watch.start(utc("2026-12-28 03:00"))
        self.assertEqual(len([mail for mail in self.mails if "데이터 없음" in mail]), 1)

    def test_one_missing_price_is_named_once_and_the_rest_is_watched(self):
        def prices(now):
            gone = utc("2026-12-28 15:00") < now < utc("2026-12-28 16:00") or utc("2026-12-28 18:00") < now < utc("2026-12-28 19:00")
            return {name: move for name, move in CALM.items() if not (gone and name == "WTI")}

        self.run_watch("2026-12-28 14:00", prices, budget=480)
        self.assertEqual(self.mails, ["⚠️ [SEW] 시세 없음: WTI"])
        self.assertEqual(self.log().count("DATA_UNAVAILABLE | no usable prices for 30 minutes: WTI"), 2)
        self.assertIn("DATA_RESTORED | prices are back: WTI", self.log())
        self.assertIn("checks=77/77", self.log())

    def test_a_short_price_gap_is_not_reported(self):
        self.run_watch("2026-12-28 14:00", lambda now: {} if now.minute < 20 else CALM, budget=480)
        self.assertEqual(self.mails, [])

    def test_odd_numbers_count_as_missing(self):
        odd = self.folder / "odd.csv"
        for value in ("True", "inf", "-inf", "9" * 400):
            odd.write_text("date,HY_OAS,SP500_POS_Z\n" + f"2026-12-28,{value},{value}\n" * 7)
            self.assertTrue(sew_watch.read_column(odd, "HY_OAS").empty, value)

    def test_a_waiting_mail_asks_for_a_watch_after_the_close(self):
        self.mail_works = False
        self.run_watch("2026-12-28 20:00", lambda now: SHOCK)
        self.mail_works = True
        self.assertTrue(sew_watch.start(utc("2026-12-29 03:00")))
        self.mails.clear()
        self.run_watch("2026-12-29 03:01", lambda now: CALM)
        self.assertEqual(len(self.mails), 1)
        self.assertFalse(sew_watch.start(utc("2026-12-29 04:00")))

    def test_a_failed_push_in_start_still_asks_for_the_watch(self):
        output = self.folder / "output"
        sew_watch.publish.return_value = False
        self.addCleanup(sew_watch.unpushed.clear)
        with mock.patch.object(sys, "argv", ["sew_watch.py", "start"]), \
                mock.patch.dict(sew_watch.os.environ, {"GITHUB_OUTPUT": str(output)}), \
                mock.patch.object(sew_watch, "needs_watch", return_value=True):
            with self.assertRaises(SystemExit):
                sew_watch.main()
        self.assertEqual(output.read_text(), "watch=true\n")

    def test_wrong_types_in_the_state_fall_back(self):
        (self.folder / "state.json").write_text('{"pending": null, "shock_level": "x", "checks": 5}')
        state = sew_watch.load_state()
        self.assertEqual((state["pending"], state["shock_level"], state["checks"]), ([], 0, 5))

    def test_broken_state_file_does_not_stop_the_watch(self):
        for content in ("", "{oops", "[]"):
            (self.folder / "state.json").write_text(content)
            self.run_watch("2026-12-28 20:00", lambda now: SHOCK)
        self.assertEqual(len(self.mails), 3)

    def test_first_start_mails_once_and_current_data_is_calm(self):
        self.assertTrue(sew_watch.start(utc("2026-12-28 14:00")))
        sew_watch.start(utc("2026-12-28 22:00"))
        self.assertEqual([m for m in self.mails if "켜졌습니다" in m], ["✅ [SEW] 새 차단기가 켜졌습니다"])

    def test_too_few_checks_are_reported_once(self):
        self.run_watch("2026-12-28 20:00", lambda now: CALM)
        self.run_watch("2026-12-28 21:10", lambda now: CALM)
        self.assertEqual(len(self.coverage_mails), 1)
        self.assertIn("session=2026-12-28 | checks=12/77", (self.folder / "alerts.log").read_text())

    def test_handover_to_a_waiting_run_keeps_the_count(self):
        self.run_watch("2026-12-28 13:00", lambda now: CALM, budget=240)
        self.run_watch("2026-12-28 17:01", lambda now: CALM)
        self.assertEqual(self.coverage_mails, [])

    def test_a_missed_session_is_reported_the_next_day(self):
        self.run_watch("2026-12-28 14:00", lambda now: CALM, budget=480)
        self.assertFalse(sew_watch.is_unfinished(self.now, sew_watch.load_state()))
        # Nobody watched on 12-29. The first start after its close asks for a watch.
        late = utc("2026-12-29 22:00")
        self.assertTrue(sew_watch.is_unfinished(late, sew_watch.load_state()))
        self.run_watch(str(late.tz_localize(None)), lambda now: CALM)
        self.assertEqual(len(self.coverage_mails), 1)
        self.assertIn("session=2026-12-29 | checks=0/77", (self.folder / "alerts.log").read_text())
        self.assertFalse(sew_watch.is_unfinished(late, sew_watch.load_state()))

    def test_short_session_expects_fewer_checks(self):
        self.run_watch("2026-12-24 14:00", lambda now: CALM)
        self.assertEqual(self.coverage_mails, [])
        self.assertIn("/41", (self.folder / "alerts.log").read_text())

    def test_first_run_does_not_judge_older_sessions(self):
        (self.folder / "state.json").write_text('{"session": "2026-12-28", "checks": 2, "credit_level": 0, "started": true}')
        self.assertFalse(sew_watch.is_unfinished(utc("2026-12-29 04:00"), sew_watch.load_state()))
        self.run_watch("2026-12-29 08:00", lambda now: CALM)
        self.assertEqual(self.coverage_mails, [])


class SharedRepositoryTest(unittest.TestCase):
    """Real git: two checkouts pushing to one remote, as on GitHub."""

    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.folder = Path(folder.name)
        self.git(self.folder, "init", "-q", "--bare", "-b", "main", "remote.git")
        self.mails = []
        sew_watch.unsent.clear()
        first = self.checkout("first")
        for name, text in {
            "sew_watch_state.json": '{"session": "2026-12-28", "shock_level": 0, "checks": 2, "closed": "2026-12-28"}',
            "sew_context_state.json": '{"credit_level": 0, "position_level": 0, "started": true}',
            "alerts.log": "old\n",
            "sew_events.log": "old\n",
        }.items():
            (first / "insights" / name).write_text(text)
        self.git(first, "add", ".")
        self.git(first, "commit", "-qm", "first")
        self.git(first, "push", "-q", "origin", "HEAD:main")

    def git(self, where, *args):
        return subprocess.run(["git", *args], cwd=where, check=True, capture_output=True, text=True).stdout

    def checkout(self, name):
        root = self.folder / name
        self.git(self.folder, "clone", "-q", "remote.git", name)
        self.git(root, "config", "user.name", "t")
        self.git(root, "config", "user.email", "t@example.com")
        self.git(root, "config", "push.default", "current")
        (root / ".git" / "info" / "attributes").write_text("insights/*.log merge=union\n")
        (root / "insights").mkdir(exist_ok=True)
        return root

    def remote(self, name):
        return self.git(self.folder / "remote.git", "show", f"main:insights/{name}")

    def use(self, root):
        """Point the module at one checkout."""
        insights = root / "insights"
        return mock.patch.multiple(
            sew_watch, ROOT=root, STATE_PATH=insights / "sew_watch_state.json",
            CONTEXT_STATE_PATH=insights / "sew_context_state.json",
            ALERTS_LOG=insights / "alerts.log", EVENTS_LOG=insights / "sew_events.log",
            send_email=lambda subject, body: self.mails.append(subject) or True,
        )

    def run_watch(self, root, begin, prices, budget=330):
        now = [utc(begin)]

        def sleep(seconds):
            now[0] += pd.Timedelta(seconds=seconds)

        with self.use(root), mock.patch.object(sew_watch, "fetch_moves", prices):
            sew_watch.watch(budget, clock=lambda: now[0], sleep=sleep)

    def test_two_overlapping_watches_both_end_well(self):
        one, two = self.checkout("one"), self.checkout("two")
        self.run_watch(two, "2026-12-29 20:50", lambda now: CALM)
        self.run_watch(one, "2026-12-29 15:35", lambda now: CALM)
        state = json.loads(self.remote("sew_watch_state.json"))
        self.assertEqual(state["checks"], 65)
        self.assertEqual(self.remote("alerts.log").count("SESSION_END"), 2)
        self.assertNotIn("<<<<", self.remote("alerts.log"))

    def test_credit_change_during_a_watch_survives_the_close(self):
        watcher = self.checkout("watcher")

        def prices(now):
            if now == utc("2026-12-29 20:00"):
                starter = self.checkout("starter")
                readings = {"HY_OAS": pd.Series([4.0, 4.0, 4.0, 4.1, 4.2, 4.3]), "SP500_POS_Z": pd.Series([0.1])}
                for values in readings.values():
                    values.index = ["2026-12-28"] * len(values)
                with self.use(starter), mock.patch.object(sew_watch, "read_column", lambda path, column: readings[column]):
                    self.assertTrue(sew_watch.start(now))
            return CALM

        self.run_watch(watcher, "2026-12-29 15:35", prices)
        self.assertEqual(json.loads(self.remote("sew_context_state.json"))["credit_level"], 1)
        self.assertEqual(json.loads(self.remote("sew_watch_state.json"))["closed"], "2026-12-29")
        self.assertEqual(len([mail for mail in self.mails if "신용" in mail]), 1)

    def test_next_run_keeps_the_shock_level(self):
        self.run_watch(self.checkout("one"), "2026-12-29 14:00", lambda now: SHOCK, budget=120)
        self.run_watch(self.checkout("two"), "2026-12-29 16:01", lambda now: SHOCK)
        self.assertEqual(len([mail for mail in self.mails if "차단기" in mail]), 1)
        self.assertEqual(json.loads(self.remote("sew_watch_state.json"))["shock_level"], 1)


if __name__ == "__main__":
    unittest.main()
