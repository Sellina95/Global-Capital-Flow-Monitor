import tempfile
import unittest
from pathlib import Path
from unittest import mock

import numpy as np
import pandas as pd

import filters.strategist_filters as sf

SPREADS = ["KR10Y_SPREAD", "JP10Y_SPREAD", "DE10Y_SPREAD", "IL10Y_SPREAD"]
AS_OF = pd.Timestamp("2026-12-24")


class TestGeoStaleSpreads(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.csv = Path(tmp.name) / "sovereign_yields.csv"
        patcher = mock.patch.object(sf, "SOVEREIGN_YIELDS_CSV", self.csv)
        patcher.start()
        self.addCleanup(patcher.stop)

        rng = np.random.default_rng(0)
        dates = pd.bdate_range(end=AS_OF, periods=90)
        self.df = pd.DataFrame({"date": dates})
        for key in ["VIX", "WTI", "GOLD", "EEM"] + SPREADS:
            self.df[key] = 50 + rng.normal(size=90).cumsum()

    def write_yields(self, last_by_country):
        dates = pd.date_range("2026-10-01", "2026-12-31")
        out = pd.DataFrame({"date": dates})
        for country, last in last_by_country.items():
            out[f"{country}10Y"] = np.where(dates == pd.Timestamp(last), 3.0, np.nan)
        out.to_csv(self.csv, index=False)

    def geo(self, df=None):
        df = self.df if df is None else df
        return sf.attach_geopolitical_ew_layer({}, df, len(df) - 1)["GEO_EW"]

    def used(self, geo):
        return [c["key"] for c in geo["components"] if c["key"] in SPREADS]

    def test_old_monthly_yields_do_not_move_score(self):
        self.write_yields(dict.fromkeys(["KR", "JP", "DE", "IL"], "2026-11-01"))
        geo = self.geo()
        without = self.geo(self.df.drop(columns=SPREADS))
        self.assertEqual(self.used(geo), [])
        self.assertEqual(geo["stale_spreads"], dict.fromkeys(SPREADS, "2026-11-01"))
        self.assertAlmostEqual(geo["score"], without["score"])
        self.assertAlmostEqual(geo["momentum"], without["momentum"])

    def test_fresh_yield_comes_back_by_itself(self):
        self.write_yields({"KR": "2026-12-14", "JP": "2026-12-13", "DE": "2026-12-23", "IL": "2026-11-01"})
        self.assertEqual(self.used(self.geo()), ["KR10Y_SPREAD", "DE10Y_SPREAD"])

    def test_observation_after_as_of_is_not_counted(self):
        self.write_yields(dict.fromkeys(["KR", "JP", "DE", "IL"], "2026-12-28"))
        self.assertEqual(self.geo()["stale_spreads"], dict.fromkeys(SPREADS))

    def test_missing_file_counts_as_stale(self):
        self.assertEqual(self.used(self.geo()), [])

    def test_report_names_what_was_excluded(self):
        self.write_yields(dict.fromkeys(["KR", "JP", "DE", "IL"], "2026-11-01"))
        text = sf.geopolitical_early_warning_filter({"GEO_EW": self.geo()})
        self.assertIn("KR10Y_SPREAD (last yield 2026-11-01)", text)


if __name__ == "__main__":
    unittest.main()
