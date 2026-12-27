import sys
import tempfile
import types
import unittest
from pathlib import Path
from unittest import mock

import pandas as pd

sys.modules.setdefault("yfinance", types.SimpleNamespace(download=None))
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from portfolio import calc_portfolio_return as calc
from portfolio import save_portfolio as save

# 2026-08-05 (수) 휴장으로 가정
DAYS = pd.to_datetime(["2026-07-31", "2026-08-03", "2026-08-04", "2026-08-06", "2026-08-07"])
PRICES = {
    "SPY": [100.0, 101.0, 102.0, 103.0, 104.0],
    "XLK": [50.0, 51.0, 51.0, 52.0, 53.0],
}
NOW = pd.Timestamp("2026-08-07 23:00", tz="America/New_York")


class BackfillTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        root = Path(tmp.name)
        self.perf = root / "perf.csv"
        (root / "log.csv").write_text(
            "date,XLK,CASH\n"
            "2026-08-03,50,50\n2026-08-04,,100\n2026-08-05,50,50\n"
            "2026-08-06,50,50\n2026-08-07,50,50\n2026-08-08,50,50\n"
        )
        # 08-04는 이미 기록돼 있다. 값이 틀려 보여도 건드리면 안 된다.
        self.perf.write_text("date,portfolio_return_pct,benchmark_return_pct\n2026-08-04,9.9,8.8\n")
        self.prices = {k: list(v) for k, v in PRICES.items()}
        self.now = NOW

        real_save, real_load = calc.save_performance_row, calc.load_portfolio_for_date
        real_cost, real_find = calc.trade_cost_for_date, calc.find_missing_dates
        real_drop = calc.drop_open_session
        log = str(root / "log.csv")
        for name, value in {
            "PORTFOLIO_LOG_PATH": log,
            "load_portfolio_for_date": lambda d: real_load(d, log),
            "trade_cost_for_date": lambda d, days: real_cost(d, days, log),
            "find_missing_dates": lambda m: real_find(m, log, str(self.perf)),
            "save_performance_row": lambda **k: real_save(**k, output_path=str(self.perf)),
            "drop_open_session": lambda c: real_drop(c, self.now),
        }.items():
            patcher = mock.patch.object(calc, name, value)
            patcher.start()
            self.addCleanup(patcher.stop)
        patcher = mock.patch.object(calc.yf, "download", self.download)
        patcher.start()
        self.addCleanup(patcher.stop)

    def download(self, ticker, **kwargs):
        if ticker not in self.prices:
            return pd.DataFrame()
        return pd.DataFrame({"Close": self.prices[ticker]}, index=DAYS)

    def run_calc(self):
        calc.main()
        return pd.read_csv(self.perf).set_index("date")

    def test_fills_gaps_with_that_days_weights_and_cost(self):
        out = self.run_calc()
        self.assertEqual(list(out.index), ["2026-08-03", "2026-08-04", "2026-08-06", "2026-08-07"])
        self.assertAlmostEqual(out.loc["2026-08-03", "portfolio_return_pct"], 1.0)
        self.assertAlmostEqual(out.loc["2026-08-03", "net_portfolio_return_pct"], 0.975)
        self.assertAlmostEqual(out.loc["2026-08-03", "benchmark_return_pct"], 1.0)

    def test_cost_compares_with_previous_trading_day(self):
        out = self.run_calc()
        # 08-05는 휴장이므로 08-04(현금) → 08-06(50%)에 한 번만 낸다.
        self.assertAlmostEqual(out.loc["2026-08-06", "trade_cost_impact_pct"], 0.025)
        self.assertAlmostEqual(out.loc["2026-08-07", "trade_cost_impact_pct"], 0.0)

    def test_existing_row_is_kept(self):
        self.assertEqual(self.run_calc().loc["2026-08-04", "portfolio_return_pct"], 9.9)

    def test_second_run_changes_nothing(self):
        self.run_calc()
        first = self.perf.read_bytes()
        self.run_calc()
        self.assertEqual(self.perf.read_bytes(), first)

    def test_missing_price_is_not_recorded_as_zero_and_is_filled_later(self):
        self.prices["XLK"][4] = float("nan")
        self.assertNotIn("2026-08-07", self.run_calc().index)
        self.prices["XLK"][4] = 53.0
        self.assertIn("2026-08-07", self.run_calc().index)

    def test_gap_in_previous_close_is_not_a_two_day_return(self):
        self.prices["SPY"][3] = float("nan")
        out = self.run_calc()
        self.assertNotIn("2026-08-06", out.index)
        self.assertNotIn("2026-08-07", out.index)

    def test_failed_ticker_download_records_nothing(self):
        del self.prices["XLK"]
        self.assertEqual(list(self.run_calc().index), ["2026-08-04"])

    def test_open_session_is_ignored(self):
        self.now = pd.Timestamp("2026-08-07 12:00", tz="America/New_York")
        self.assertNotIn("2026-08-07", self.run_calc().index)

    def test_trade_log_uses_same_flat_cost(self):
        self.assertEqual(save.COST_PCT_ONE_WAY, calc.COST_PCT_ONE_WAY)
        trades = Path(self.perf).parent / "trades.csv"
        with mock.patch("os.makedirs"):
            save.save_trade_log({"XLU": 20.0}, {"XLK": 10.0}, {"VIX": 40}, str(trades))
        out = pd.read_csv(trades).set_index("etf")
        self.assertEqual(list(out["total_cost_pct"]), [0.05, 0.05])
        self.assertAlmostEqual(out.loc["XLU", "trade_cost_impact_pct"], 0.01)
        self.assertAlmostEqual(out.loc["XLK", "trade_cost_impact_pct"], 0.005)


if __name__ == "__main__":
    unittest.main()
