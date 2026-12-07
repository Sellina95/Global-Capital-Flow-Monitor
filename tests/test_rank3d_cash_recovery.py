import ast
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "filters/strategist_filters.py"

def extract_rank_engine():
    tree = ast.parse(SOURCE.read_text())

    nodes = [
        n for n in ast.walk(tree)
        if isinstance(n, ast.If)
        and ast.unparse(n.test) == "deleveraging_required"
        and "FORCED_DELEVERAGE_ACCEPT" in ast.unparse(n)
        and "RANK_CHANGE_SUPPRESSED" in ast.unparse(n)
    ]

    assert len(nodes) == 1

    return compile(
        ast.Module(body=nodes, type_ignores=[]),
        str(SOURCE),
        "exec",
    )

ENGINE = extract_rank_engine()

def run_rank(
    prev,
    ceiling,
    accepted,
    target,
    same_rank=False,
    count=0,
    same_day=False,
):
    env = {
        "deleveraging_required": ceiling < prev,
        "leveraging_required": ceiling > prev,
        "prev_exposure": prev,
        "final_exposure": ceiling,
        "accepted_rank": "Financials|Health Care",
        "raw_rank": (
            "Financials|Health Care" if same_rank
            else "Industrials|Consumer Staples"
        ),
        "accepted_target_weights": dict(accepted),
        "raw_target_weights": dict(target),
        "pending_rank": "Industrials|Consumer Staples",
        "pending_count": count,
        "last_processed_date": (
            "2026-12-03" if same_day
            else "2026-12-02"
        ),
        "today_rank_date": "2026-12-03",
        "FILTER18_RANK_CONFIRM_DAYS": 3,
        "rank_state_was_uninitialized": False,
    }

    exec(ENGINE, env)

    return (
        sum(env["weights"].values()),
        env["rank_action"],
        env["pending_count"],
    )

class Rank3DCashRecoveryTests(unittest.TestCase):

    def test_incident_20261203(self):
        raw = {
            "Industrials": 4.2,
            "Consumer Staples": 3.8,
            "Health Care": 3.8,
            "Energy": 3.3,
            "Consumer Discretionary": 3.1,
            "Financials": 2.3,
            "Communication Services": 2.4,
            "Materials": 1.1,
        }

        equity, action, count = run_rank(
            0, 24, {"Financials": 0}, raw
        )

        self.assertAlmostEqual(equity, 24)
        self.assertEqual(action, "CASH_RECOVERY_ACCEPT")
        self.assertEqual(count, 0)

    def test_deadman_entry(self):
        result = run_rank(
            18, 0, {"Financials": 18},
            {"Financials": 0}
        )

        self.assertEqual(result[0], 0)
        self.assertEqual(
            result[1], "FORCED_DELEVERAGE_ACCEPT"
        )

    def test_cash_hold(self):
        result = run_rank(
            0, 0, {"Financials": 0},
            {"Industrials": 0}
        )

        self.assertEqual(result[0], 0)

    def test_no_eligible_sectors(self):
        result = run_rank(
            0, 24, {"Financials": 0},
            {"Industrials": 0}
        )

        self.assertEqual(result[0], 0)
        self.assertNotEqual(
            result[1], "CASH_RECOVERY_ACCEPT"
        )

    def test_recovery_stage_one(self):
        result = run_rank(
            0, 12, {"Financials": 0},
            {"Industrials": 6, "Health Care": 6}
        )

        self.assertEqual(result[0], 12)

    def test_recovery_stage_two_same_rank(self):
        result = run_rank(
            12, 24, {"Financials": 12},
            {"Financials": 24},
            same_rank=True
        )

        self.assertEqual(result[0], 24)

    def test_recovery_stage_two_changed_rank(self):
        result = run_rank(
            12, 24, {"Financials": 12},
            {"Industrials": 24}
        )

        # Existing Rank3D confirmation remains active.
        self.assertEqual(result[0], 12)
        self.assertEqual(
            result[1], "RANK_CHANGE_SUPPRESSED"
        )

    def test_normal_rank_change(self):
        result = run_rank(
            10, 24, {"Financials": 10},
            {"Industrials": 24}
        )

        self.assertEqual(result[0], 10)
        self.assertEqual(
            result[1], "RANK_CHANGE_SUPPRESSED"
        )

    def test_rank_confirmation(self):
        result = run_rank(
            10, 24, {"Financials": 10},
            {"Industrials": 24},
            count=2
        )

        self.assertEqual(result[0], 24)
        self.assertEqual(result[1], "RANK_CONFIRMED")

    def test_same_day_rerun(self):
        result = run_rank(
            10, 24, {"Financials": 10},
            {"Industrials": 24},
            count=1, same_day=True
        )

        self.assertEqual(result[2], 1)

    def test_rebrake(self):
        result = run_rank(
            24, 0, {"Industrials": 24},
            {"Industrials": 0}
        )

        self.assertEqual(result[0], 0)

    def test_partial_eligible_allocation(self):
        result = run_rank(
            0, 24, {"Financials": 0},
            {"Industrials": 8}
        )

        # A ceiling is not a mandatory allocation.
        self.assertEqual(result[0], 8)


if __name__ == "__main__":
    unittest.main()
