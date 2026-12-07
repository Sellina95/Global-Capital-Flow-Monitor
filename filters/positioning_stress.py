    # filters/positioning_stress.py

from typing import Any, Dict


def _to_float(value, default=0.0):
    if value is None:
        return default

    if isinstance(value, dict):
        for key in ["today", "value", "latest", "close", "price", "current"]:
            if key in value:
                return _to_float(value.get(key), default)
        return default

    try:
        return float(value)
    except (TypeError, ValueError):
        return default


# 원인:
# report 블록 안에서 {term_note} / {front_note} / {gamma_note} / {positioning_note}
# 쓰는데 위에서 해당 변수 초기화가 누락됐거나
# 함수 들여쓰기 꼬여서 scope 밖.

# positioning_stress_filter 함수 시작부를 아래처럼 통째로 교체


def positioning_stress_filter(market_data: Dict[str, Any]) -> str:
    """
    12.8) Positioning Stress Filter [SHADOW]
    """


    vix = _to_float(market_data.get("VIX"))

    vix3m_raw = market_data.get("VIX3M")

    if isinstance(vix3m_raw, dict):
        vix3m = _to_float(vix3m_raw.get("today"))

    else:
        vix3m = _to_float(vix3m_raw)
    vix9d_raw = market_data.get("VIX9D")

    if isinstance(vix9d_raw, dict):
        vix9d = _to_float(vix9d_raw.get("today"))

    else:
        vix9d = _to_float(vix9d_raw)



    gamma = _to_float(market_data.get("DEALER_GAMMA_BIAS"), None)
    spx_pos = _to_float(market_data.get("SP500_POS_Z"), None)
    cta = _to_float(market_data.get("CTA_MOMENTUM_SCORE"), None)

    score = 0

    # 반드시 먼저 초기화
    term_note = "VIX3M data missing"
    front_note = "VIX9D data missing"
    gamma_note = "Gamma unavailable"
    positioning_note = "Positioning unavailable"

    # =========================================================
    # 1) VIX Term Structure (VIX3M vs VIX)
    # =========================================================
    if vix > 0 and vix3m > 0:
        spread = vix3m - vix

        if spread > 2:
            score += 2
            term_note = f"VIX3M-VIX={spread:.2f} → healthy contango / stable structure"
        elif spread > 0:
            score += 1
            term_note = f"VIX3M-VIX={spread:.2f} → mild contango"
        elif spread > -2:
            score -= 1
            term_note = f"VIX3M-VIX={spread:.2f} → flattening / caution"
        else:
            score -= 3
            term_note = f"VIX3M-VIX={spread:.2f} → backwardation / stress event"

    # =========================================================
    # 2) Front-end hedge demand (VIX9D vs VIX)
    # =========================================================
    if vix > 0 and vix9d > 0:
        front_ratio = vix9d / vix

        if front_ratio < 0.95:
            score += 1
            front_note = f"VIX9D/VIX={front_ratio:.2f} → calm front-end hedge"
        elif front_ratio <= 1.05:
            front_note = f"VIX9D/VIX={front_ratio:.2f} → neutral short-term hedge"
        else:
            score -= 2
            front_note = f"VIX9D/VIX={front_ratio:.2f} → front-end panic hedge"

    # =========================================================
    # 3) Gamma
    # =========================================================
    if (gamma is not None and gamma > 1):
        score -= 2
        gamma_note = "Positive gamma extreme → dealer-supported squeeze risk"
    elif (gamma is not None and gamma > 0):
        score -= 1
        gamma_note = "Positive gamma mild"
    elif (gamma is not None and gamma < -1):
        score += 1
        gamma_note = "Negative gamma unwind risk but less artificial upside"

    # =========================================================
    # 4) Positioning
    # =========================================================
    if (spx_pos is not None and spx_pos > 2):
        score -= 2
        positioning_note = "Crowded long positioning"
    elif (spx_pos is not None and spx_pos > 1):
        score -= 1
        positioning_note = "Elevated long positioning"
    elif (spx_pos is not None and spx_pos < -1):
        score += 1
        positioning_note = "Reset / under-owned market"

    if (cta is not None and cta > 1):
        score -= 1
    elif (cta is not None and cta < 0):
        score += 1

    # =========================================================
    # Label
    # =========================================================
    if score >= 4:
        label = "STRUCTURAL_RISK_ON"
    elif score >= 1:
        label = "STABLE_BUT_CROWDED"
    elif score >= -3:
        label = "SQUEEZE_RISK"
    else:
        label = "POSITIONING_STRESS_EVENT"

    
    # -----------------------------------------
    # 18.0 Sector Allocation Mapping
    # -----------------------------------------
    if label == "STRUCTURAL_RISK_ON":
        positioning_state = "CALM"
        positioning_score_18 = 0
        squeeze_risk = "LOW"

    elif label == "STABLE_BUT_CROWDED":
        positioning_state = "ELEVATED"
        positioning_score_18 = -1
        squeeze_risk = "MEDIUM"

    elif label == "SQUEEZE_RISK":
        positioning_state = "SQUEEZE_RISK"
        positioning_score_18 = -3
        squeeze_risk = "HIGH"

    else:  # POSITIONING_STRESS_EVENT
        positioning_state = "STRESSED"
        positioning_score_18 = -2
        squeeze_risk = "HIGH"

    if (gamma is not None and gamma > 1):
        gamma_signal = "CALL_OVERHEATED"
    elif (gamma is not None and gamma > 0):
        gamma_signal = "STABLE"
    elif (gamma is not None and gamma < -1):
        gamma_signal = "SHORT_GAMMA"
    elif gamma is None:
        gamma_signal = "UNAVAILABLE"
    else:
        gamma_signal = "STABLE"

    if vix > 0 and vix3m > 0 and vix9d > 0:
        if (vix3m - vix) <= -2:
            vol_structure = "DISLOCATION"
        elif (vix9d / vix) > 1.05:
            vol_structure = "INVERTED_SHORT_TERM"
        elif (vix3m - vix) > 2 and (vix9d / vix) < 0.95:
            vol_structure = "NORMAL"
        else:
            vol_structure = "COMPRESSION"
    else:
        vol_structure = "COMPRESSION"

    if label == "STRUCTURAL_RISK_ON":
        positioning_interpretation = (
            "Positioning remains healthy and does not appear excessively crowded."
        )

    elif label == "STABLE_BUT_CROWDED":
        positioning_interpretation = (
            "Positioning is becoming crowded, but market structure remains stable."
        )

    elif label == "SQUEEZE_RISK":
        positioning_interpretation = (
            "Positioning is stretched and vulnerable to squeeze-driven reversals."
        )

    else:
        positioning_interpretation = (
            "Positioning stress is elevated and market fragility has increased."
        )

    market_data["POSITIONING_LABEL"] = label
    market_data["POSITIONING_INTERPRETATION"] = positioning_interpretation

    market_data["POSITIONING_STATE"] = positioning_state
    market_data["POSITIONING_SCORE_18"] = positioning_score_18
    market_data["SQUEEZE_RISK"] = squeeze_risk
    market_data["GAMMA_SIGNAL"] = gamma_signal
    market_data["VOL_STRUCTURE"] = vol_structure

    print(
        "[DEBUG][POSITIONING_18]",
        positioning_state,
        positioning_score_18,
        squeeze_risk,
        gamma_signal,
        vol_structure,
    )
    report = f"""

### 12.8) Positioning Stress Filter [SHADOW]

- **Score:** {score}
- **Label:** {label}
- **Strategic Interpretation:** {positioning_interpretation}

**Positioning Notes**
- Term Structure: {term_note}
- Short-Term Hedge: {front_note}
- Gamma Structure: {gamma_note}
- Positioning: {positioning_note}

📌 Shadow Note: This filter estimates whether current market behavior reflects structural participation or unstable positioning stress (squeeze / unwind / panic). No impact on Final Exposure or Phase, but used as context for Sector Allocation risk controls.
"""

    return report