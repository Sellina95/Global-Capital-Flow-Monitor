from pathlib import Path
import sys

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from filters.decision_layer import war_room_final_decision_filter


def _base_market_data():
    return {
        "RECOMMENDED_EXPOSURE": 37,
        "FINAL_STATE": {
            "risk_action": "HOLD",
            "risk_budget": 50,
            "phase": "RISK_ON",
        },
        "SEW_STATE": {
            "status": "STABLE",
            "event_type": "N/A",
        },
        "DIVERGENCE_STATE": {
            "status": "ALIGNED",
            "action": "HOLD",
        },
        "WARNING_SIGNALS": {},
        "DRIFT": {
            "state": "STABLE",
            "label": "N/A",
            "score": 0,
        },
        "INSTITUTIONAL_FLOW": {
            "score": 0,
            "state": "N/A",
        },
        "FINAL_ACTION": {
            "action": "HOLD",
            "size": "NONE",
            "confidence": "LOW",
            "reason": [],
        },
    }


def test_sew_deadman_cannot_override_exposure():
    data = _base_market_data()
    data["SEW_STATE"] = {
        "status": "DEADMAN",
        "event_type": "LIQUIDATION_SHOCK",
    }

    war_room_final_decision_filter(data)

    decision = data["FINAL_DECISION"]

    assert decision["base_exposure"] == 37
    assert decision["exposure"] == 37
    assert decision["advisory_exposure"] == 0


def test_missing_recommended_exposure_fails_closed():
    data = _base_market_data()
    data.pop("RECOMMENDED_EXPOSURE")

    with pytest.raises(
        ValueError,
        match="RECOMMENDED_EXPOSURE unavailable",
    ):
        war_room_final_decision_filter(data)
