import json
import sys
import tempfile
import types
import unittest
from pathlib import Path

import pandas as pd

sys.modules.setdefault("yfinance", types.SimpleNamespace(download=None))
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from portfolio import survival_shadow as shadow
from portfolio.survival_policy import DailyInput, SurvivalPolicy, next_exposure, next_loss_stage, run

POLICY = SurvivalPolicy()


def days(n, start="2026-01-01"):
    return [d.strftime("%Y-%m-%d") for d in pd.bdate_range(start, periods=n)]


def simulate(danger, returns=None, exposure=60.0):
    dates = days(len(danger))
    inputs = [DailyInput(d, exposure, bool(k), {"SPY": 1.0}) for d, k in zip(dates, danger)]
    moves = returns or [0.0] * len(danger)
    return run(inputs, {"SPY": dict(zip(dates, moves))})


class PolicyTest(unittest.TestCase):
    def test_stage_caps_hold_the_line_in_a_25_percent_crash(self):
        # 각 단계에서 가장 나쁜 출발점(다음 선 바로 앞)에 25% 폭락을 더한다.
        stages = POLICY.loss_stages
        for (_, cap), (next_line, _) in zip(stages, stages[1:]):
            loss = 1 - (1 - next_line) * (1 - cap / 100 * 0.25)
            self.assertLessEqual(loss, 0.10)
        self.assertEqual(stages[-1][1], 0.0)

    def test_small_gap_does_not_trade(self):
        self.assertEqual(next_exposure(20, 28, 28, False, 28, POLICY), 20)
        self.assertEqual(next_exposure(10, 28, 28, False, 28, POLICY), 19)

    def test_danger_cuts_at_once_without_band(self):
        self.assertEqual(next_exposure(20, 18, 28, True, 28, POLICY), 18)

    def test_danger_never_raises_exposure(self):
        rows = simulate([0] * 10 + [1] * 10, exposure=60)
        held = [r["exposure"] for r in rows[9:]]
        self.assertEqual(held, sorted(held, reverse=True))

    def test_long_danger_does_not_cycle_back_to_full(self):
        # 예전 오류 1: HY가 6 이상인 채로 회복이 끝나 0 > 25 > 50 > 100 > 0을 반복했다.
        rows = simulate([0] * 10 + [1] * 40)
        self.assertEqual({r["wish"] for r in rows[12:]}, {12})

    def test_reentry_is_one_step_per_calm_day(self):
        rows = simulate([1] * 5 + [0] * 4)
        self.assertEqual([r["wish"] for r in rows[4:]], [12, 24, 42, 60, 60])

    def test_false_recovery_steps_down_again(self):
        rows = simulate([1] * 5 + [0, 1, 0, 1])
        self.assertEqual([r["wish"] for r in rows[4:]], [12, 24, 12, 24, 12])

    def test_first_calm_day_never_buys_above_todays_wish(self):
        # 목표 55, 38, 22, 11, 22의 평균은 29.6이지만 오늘 목표는 22다.
        self.assertEqual(next_exposure(11, 22, 29.6, False, 28, POLICY), 16.5)
        self.assertEqual(next_exposure(20, 18, 29.6, False, 28, POLICY), 20)

    def test_loss_stage_needs_recovery_and_calm(self):
        self.assertEqual(next_loss_stage(0, 0.07, False, POLICY), 2)
        self.assertEqual(next_loss_stage(2, 0.055, False, POLICY), 2)
        self.assertEqual(next_loss_stage(2, 0.045, True, POLICY), 2)
        self.assertEqual(next_loss_stage(2, 0.01, False, POLICY), 1)

    def test_low_stage_can_buy_again(self):
        # 상한 5%에서 문턱이 10%p 그대로면 영원히 현금에 머문다.
        self.assertGreater(next_exposure(0, 60, 60, False, 5, POLICY), 0)

    def test_decision_does_not_use_same_day_return(self):
        a = simulate([0] * 20, [0.0] * 19 + [-0.25])
        b = simulate([0] * 20)
        self.assertEqual(a[-1]["exposure"], b[-1]["exposure"])
        self.assertLess(a[-1]["nav"], b[-1]["nav"])

    def test_missing_price_stops_instead_of_zero(self):
        dates = days(5)
        with self.assertRaises(ValueError):
            run([DailyInput(d, 60, False, {"XLK": 1}) for d in dates], {"XLK": {}})


class ShadowTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.path = str(Path(tmp.name) / "inputs.csv")

    def market(self, **extra):
        return {
            "F15_EXPOSURE_BEFORE_DEADMAN": 55.0,
            "FILTER15_PREV_DEADMAN": False,
            "PM_FINAL_ALLOCATION": {"etf_weights": {"XLK": 20.0}},
            **extra,
        }

    def test_rerun_replaces_same_day_and_applies_geo_cut(self):
        shadow.record_input(self.market(), "2026-01-05", self.path)
        geo = {"status": "CONSTRAINED", "exposure_delta": -10}
        shadow.record_input(self.market(GEO_OVERLAY=geo), "2026-01-05", self.path)
        df = pd.read_csv(self.path)
        self.assertEqual(df["exposure"].tolist(), [45.0])
        self.assertEqual(json.loads(df["mix"][0]), {"XLK": 20.0})

    def test_weekend_reports_do_not_advance_steps(self):
        # 예전 오류 2: 주말 재실행이 거래일처럼 세어졌다. 금요일 이후 입력은 월요일에 하나만 쓴다.
        frame = pd.DataFrame(
            [("2026-01-09", 50, 1, "{}"), ("2026-01-10", 51, 0, "{}"), ("2026-01-11", 52, 0, "{}"),
             ("2026-01-12", 53, 0, "{}")],
            columns=["date", "exposure", "danger", "mix"],
        )
        out = shadow.align_to_sessions(frame, ["2026-01-09", "2026-01-12", "2026-01-13"])
        self.assertEqual([(d.date, d.exposure) for d in out], [("2026-01-12", 52), ("2026-01-13", 53)])

    def test_build_log(self):
        dates = days(12)
        frame = pd.DataFrame({"date": dates, "exposure": 60, "danger": 0, "mix": '{"XLK": 1}'})
        index = pd.to_datetime(dates)
        closes = {t: pd.Series([100 + i for i in range(12)], index, dtype=float) for t in ("SPY", "XLK")}
        log = shadow.build_log(frame, closes)
        self.assertEqual(len(log), 11)
        self.assertGreater(log["nav"].iloc[-1], 1)
        self.assertEqual(set(json.loads(log["weights"].iloc[-1])), {"XLK"})


if __name__ == "__main__":
    unittest.main()
