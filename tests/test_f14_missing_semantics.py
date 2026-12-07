import sys
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from filters.strategist_filters import divergence_monitor_filter


class F14MissingSemanticsTest(unittest.TestCase):

    def test_missing_positioning_is_visible_and_not_synthetic(self):
        market_data = {
            "POLICY_BIAS_LINE": "MIXED",
            "MARKET_REGIME": "MIXED",
            "VIX": {"today": 20},
            "SP500_POS_Z": None,
            "DEALER_GAMMA_BIAS": None,
            "CTA_MOMENTUM_SCORE": None,
        }

        report = divergence_monitor_filter(market_data)

        self.assertGreaterEqual(report.count("UNAVAILABLE"), 3)
        self.assertEqual(
            market_data["FILTER14_DATA_QUALITY"],
            "DEGRADED",
        )
        self.assertEqual(
            set(market_data["FILTER14_MISSING_INPUTS"]),
            {
                "SP500_POS_Z",
                "DEALER_GAMMA_BIAS",
                "CTA_MOMENTUM_SCORE",
            },
        )

    def test_real_zero_values_are_valid_observations(self):
        market_data = {
            "POLICY_BIAS_LINE": "MIXED",
            "MARKET_REGIME": "MIXED",
            "VIX": {"today": 20},
            "SP500_POS_Z": 0.0,
            "DEALER_GAMMA_BIAS": 1.0,
            "CTA_MOMENTUM_SCORE": 0.0,
        }

        report = divergence_monitor_filter(market_data)

        self.assertNotIn("UNAVAILABLE", report)
        self.assertEqual(
            market_data["FILTER14_DATA_QUALITY"],
            "COMPLETE",
        )
        self.assertEqual(
            market_data["FILTER14_MISSING_INPUTS"],
            [],
        )


if __name__ == "__main__":
    unittest.main()
