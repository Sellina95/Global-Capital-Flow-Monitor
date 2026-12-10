# ENGINE DIAGNOSTICS
**Date:** 2026-12-11
**Data as of:** 2026-12-10

## ⚡ Strategic War Room (통합 대응)
> **시스템 상태: ✅ STABLE**
> **판단 요약: 구조-가격-수급 정렬 / 실시간 이상징후 없음 / 데드맨 정상**
### 🎯 Exposure Framework
- **Base Exposure (전략 기준): 40%**
- **Final Exposure (실행 기준): 40%**

- **Portfolio Stance:** REDUCE / 40%

- **[14번 구조·수급 괴리]:** ✅ **ALIGNED** -> **해석:** 구조와 가격, 수급이 조화를 이루며 추세 유지 중
### 🟢 Current SEW Status
- **SEW:** STABLE | ✅ SEW STABLE — 이상징후 없음 (5개 자산 정상 범위)
- **Event Type:** NORMAL → 정상 상태 / 구조적 리스크 없음
- **Spike Monitor:** Spike 0 / Extreme 0
- **Current Reason:** Normal intraday conditions

- **[15번 Hard Deadman]:** ✅ PASS
- **[14번 수급 시그널]:** 🚨 **STAY (포지션 유지)**

### 🔬 Structural Layer (12.5~12.8)
- **Structural Layer:**
  - Growth Sustainability → **FRAGILE_EXPANSION** (Expansion remains possible, but the growth structure is not yet broad or durable. Monitor demand confirmation.)
  - Flow Authenticity → **EARLY_ROTATION** (Participation is emerging, but confirmation remains limited.)
  - Leadership Breadth → **SELECTIVE_EXPANSION** (Leadership is improving selectively, but broad market confirmation remains incomplete.)
  - Positioning Stress → **STABLE_BUT_CROWDED** (Positioning is becoming crowded, but market structure remains stable.)

## 🎯 Final Decision (War Room Override)
- **Final Action:** **REDUCE**
- **Final Exposure:** **40%**
- **Base Context:** phase=TRANSITION / MIXED / narrative=REDUCE / base_exposure=40%
- **SEW:** STABLE / NORMAL
- **Divergence:** ALIGNED / **STAY (포지션 유지)**
- **Drift:** WEAK DRIFT (노이즈 가능) / NEUTRAL / NONE / score=1
- **Flow:** 👀 EARLY TRACE / score=3
- **Gamma:** 🟡 VOL STRESS TRANSITION
- **Tactical Action:** HOLD / NONE / LOW
- **Positioning:** pos_z=-0.26
- **Warning Score:** 2 (6.5 상관관계 붕괴, 6.6 섹터 상관관계 붕괴)
- **Tactical Why:** No actionable alignment
- **Why:** SEW STABLE → 실시간 이상징후 없음 → Divergence ALIGNED → 구조·가격·수급 정렬 → Narrative Action=REDUCE 반영 → Warning Score 2 → 섹터/상관관계 경고, 총노출 추가 감산 없이 배분 보수화 → Tactical=HOLD / Flow=👀 EARLY TRACE(3) / Drift=WEAK DRIFT (노이즈 가능)(1) / Gamma=🟡 VOL STRESS TRANSITION → Tactical HOLD/MONITOR → 최종판단 변경 없음

### 🚩 Market Regime Status
- **국면 전환 감지:** 🚨 **TRANSITION / MIXED (전환·혼조)** → **TRANSITION / MIXED**
- **Structural Regime:** **UNKNOWN_TRANSITION**

---

## 📊 Daily Macro Signals

- **미국 10년물 금리**: 4.981  (-0.46% vs 5.004)
- **달러 인덱스**: 105.456  (+0.68% vs 104.740)
- **WTI 유가**: 82.530  (+0.29% vs 82.290)
- **변동성 지수 (VIX)**: 20.520 (-6.00% vs 21.830)
- **원/달러 환율**: 1324.320  (+0.96% vs 1311.710)

---

## 🧭 Strategist Commentary (Seyeon’s Filters)

### 🧩 1) Market Regime Filter
- **정의:** 지금 어떤 장(場)인지 판단하는 *시장 국면 필터*
- **추가 이유:** 같은 지표도 ‘국면’에 따라 의미가 완전히 달라지기 때문

- **VIX 레벨:** 20.52 → **High (Risk-off bias)**
- **핵심 조합(전일 대비 방향):** US10Y(↓) / DXY(↑) / VIX(↓)
- **판정:** **TRANSITION / MIXED | Flow:  (Flow Weak)**
- **근거:** Macro Narrative=UNKNOWN_TRANSITION / Policy=MIXED / Credit=WATCH

### 💧 2) Liquidity Filter (Enhanced)
- **질문:** 시장에 새 돈이 들어오는가, 말라가는가?
- **추가 이유:** US10Y/DXY/VIX는 ‘시장의 기대’를 보여주고, FCI는 ‘현실의 압박’을, Real Rates는 ‘위험을 감수할 유인’을 보여준다.

- **기대(가격) 신호:** US10Y(↓) / DXY(↑) / VIX(↓)
- **현실(FCI):** value=-0.422 / level=EASY (완화) / update=low-frequency | as of: 2026-12-10 (latest available)
- **유인(Real Rates):** value=2.880 / level=RESTRICTIVE (유인↓) / dir(→) | as of: 2026-12-10 (latest available)
- **판정:** **LIQUIDITY MIXED / FRAGILE (혼조·취약)**
- **근거:** 기대(가격)와 현실(FCI)/유인(실질금리) 정렬이 불완전
- **Note:** FCI는 저빈도 금융환경 프록시로 level 중심 해석, Real Rates는 영업일 기준 변화 방향을 함께 반영함

### 🏛️ 3) Policy Filter (with Expectations)
- **질문:** 중앙은행·정책 환경은 완화인가, 긴축인가?

- **가격(현재) 신호:** US10Y(↓) / DXY(↑) / VIX(↓)
- **Policy Bias: MIXED (혼조) (WEAK, score=+0.5) | REAL_RATEΔ +0.000 / FCI value=-0.422 (low-frequency) / DXYΔ +0.716 / US10YΔ -0.023**
- **Expectations: dict received.**

- **판정:** **POLICY MIXED (정책 신호 혼조)**
- **근거:** 금리/달러/변동성 신호가 완전히 정렬되지 않음
- **한줄요약 ~~** 구조=MIXED (혼조)(WEAK)는 참고, 가격=POLICY MIXED (정책 신호 혼조) 중심 → 최종 POLICY MIXED (정책 신호 혼조)

### 🧰 4) Fed Plumbing Filter (TGA/RRP/Net Liquidity)
- **질문:** 시장의 ‘달러 체력’은 늘고 있나, 줄고 있나?
- **추가 이유:** 금리·달러가 안정적이어도 유동성이 빠지면 리스크 자산은 쉽게 흔들릴 수 있음
- **Liquidity as of:** 2026-12-02 (FRED latest)
- **NET_LIQ level:** 5775072.1
- **TGA level:** 962700.0
- **RRP level:** 0.876
- **방향(전일 대비):** TGA(↑) / RRP(↑) / NET_LIQ(↓)
- **판정:** **LIQUIDITY DRAINING (유동성 흡수)**
- **근거:** Net Liquidity↓ → 시장 내 달러 여력 축소 가능
- **Note:** TGA/RRP/WALCL은 매일 갱신되지 않을 수 있어, 리포트에는 ‘최근 available 값’을 반영함

### 🌡️ 4.2) High Yield Spread Filter (HY OAS)
- **질문:** 시장 공포의 ‘온도’는 올라가고 있나, 내려가고 있나?
- **추가 이유:** HYG/LQD가 ‘방향’이라면, HY Spread는 ‘강도(얼마나 무서워하는지)’를 보여줌
- **Spread as of:** 2026-12-08 (FRED latest)
- **HY_OAS level:** 3.60% → **WARM (경계)**
- **방향(전일 대비):** HY_OAS(↓) / -0.83%
- **판정:** **CREDIT WATCH**
- **근거:** 스프레드 상승 구간 진입 → 리스크 프리미엄 확대 가능 / 스프레드가 좁혀지는 중 → 공포 온도 완화
- **Note:** HY OAS는 매일 갱신되지 않을 수 있어, ‘최근 available 값’을 반영함

### 🧾 4.5) Credit Stress Filter (HYG vs LQD)
- **질문:** 크레딧 시장이 먼저 ‘리스크오프’를 말하고 있는가?
- **추가 이유:** HYG가 LQD보다 약해지면, 시장이 ‘위험을 감수할 이유가 없다’고 판단하기 시작했을 가능성
- **방향(전일 대비):** HYG(↑) / LQD(↑)
- **HYG:** today 76.275 / prev 76.210 / pct 0.09%
- **LQD:** today 103.700 / prev 103.230 / pct 0.46%
- **판정:** **CREDIT NEUTRAL**
- **근거:** HYG/LQD 방향성이 뚜렷하지 않음

### 📌 5) Directional Signals (Legacy Filters)
**추가 이유:** 개별 자산의 단기 방향성과 노이즈 강도를 구분해 과도한 해석을 방지하기 위함
- 미국 금리(US10Y) **(Strong, -0.46%)** → 완화 기대 강화
- DXY **(Strong, +0.68%)** → 달러 강세/신흥국 부담
- WTI **(Mild, +0.29%)** → 인플레 재자극 가능성
- VIX **(Strong, -6.00%)** → 심리 개선/리스크온
- 원/달러(USDKRW) **(Strong, +0.96%)** → 원화 약세/수급 부담
- HYG (High Yield ETF) **(Noise, +0.09%)** → 크레딧 위험선호↑
- LQD (IG Bond ETF) **(Clear, +0.46%)** → 우량채 강세(리스크오프 성향)

### 🧩 6) Cross-Asset Filter (자산군 연쇄 반응 분석)
- **추가 이유:** 단일 지표의 노이즈를 제거하고, 매크로 충격이 자산군 전반으로 확산되는 **전이 경로(Transmission Path)**를 파악하기 위함

- **금리 하락(US10Y↓)** → 할인율 압박 완화 → 달러 약세(DXY↓) 유도: **위험자산(Growth/EM) 선호 심리 강화 및 유동성 환경 개선**
- **변동성 하락(VIX↓)** → 심리 개선(Risk-On): **자산군 전반의 위험 수용 여력(Risk Appetite) 회복 및 랠리 지속 가능성**
- **유가 상승(WTI↑)** → 기대 인플레이션 자극: **제조/운송업 비용 부담 가중 및 중앙은행의 긴축 유지 명분 강화**

> **[Strategic Note]:** 위 연쇄 반응이 역사적 상관관계에서 벗어날 경우, **6.5) Correlation Break Monitor**를 통해 국면 전환 여부를 정밀 판별함

### 🌊 Drift Monitor (v4)
- **정의:** 누적 흐름 + ATR 기반 강도 감지

- **SPY:** 🔴 DOWN | Short-term: SHORT DOWN | 1D=-0.82% / 5D=-2.75% | Strength: LOW
- **WTI:** 🟡 REBOUND | Short-term: SHORT DOWN | 1D=+0.55% / 5D=-2.25% | Strength: LOW
- **DXY:** 🟢 UP | Short-term: SHORT UP | 1D=+0.79% / 5D=+0.42% | Strength: LOW
- **GOLD:** 🔴 DOWN | Short-term: SHORT DOWN | 1D=-0.88% / 5D=-0.07% | Strength: LOW

- **Drift Score:** 1
- **State:** **WEAK DRIFT (노이즈 가능)**
- **Label:** NEUTRAL
- **SEW Combo Signal:** NONE

- **Market Drift Summary:**
  - Equity (SPY): 🔴 DOWN / SHORT DOWN
  - Oil (WTI): 🟡 REBOUND / SHORT DOWN
  - Dollar (DXY): 🟢 UP / SHORT UP
  - Gold (GOLD): 🔴 DOWN / SHORT DOWN

- **Drivers:**
  - Defensives lagging

### ⚠ 6.5) Correlation Break Monitor
Correlation Break Detected:
- US10Y ↓ but SPY ↓

So What?
- 결론: **공식이 깨진 구간** → 총노출 추가 감산보다 **추격 자제 + 퀄리티/리더 중심 배분**

### ⚠ 6.6) Sector Correlation Break Monitor
Correlation Break Detected:
- US10Y ↓ but XLF ↓

So What?
- 결론: **섹터 ‘공식’이 깨진 구간** → 총노출 추가 감산보다 **섹터 배분 보수화 + 리더 중심**

### 🧩 7) Risk Exposure Filter (숨은 리스크 분석)
- **추가 이유:** 숫자는 괜찮아 보여도 그 뒤에 숨은 리스크를 식별하기 위함

- **VIX 하락(VIX↓)** → 심리 안정: 리스크 수용 여력 개선
- **금리 하락(US10Y↓)** → 완화 기대/할인율 부담 완화 가능
- **달러 강세(DXY↑)** → 신흥국·원자재·원화 등 위험자산에 부담
- **유가 상승(WTI↑)** → 인플레 압력/실질소득 부담 가능

### 🛰️ 7.2) Geopolitical Early Warning Monitor (FX/Commodities Composite)
- **Geo Stress Score (z-composite):** **+0.23**  *(Level: NORMAL)*
- **Coverage:** 100% *(used weight: 1.30 / defined weight: 1.30)*
- **3D Avg Score:** +0.24
- **Geo Momentum:** -0.00 *(Status: FLAT)*

**Historical Pattern Match (Cosine Similarity):**
- **Closest Historical Match:** Taiwan_Tension
- **Cosine Similarity Score:** 0.504
- **Similarity Signal:** Weak Historical Match
- **Top Similarity Matches:**
  - Taiwan_Tension: 0.504
  - China_Trade_2018: 0.491
  - Ukraine_2022: 0.422
- **Top Drivers:**
  - USDCNH: z_used=+2.22 (z1d=+2.36, z5d=+2.02, raw_w=0.18, norm_w=0.14) → contrib=+0.31
  - EMB: z_used=-0.73 (z1d=+0.65, z5d=+0.86, raw_w=0.12, norm_w=0.09) → contrib=-0.07
  - USDJPY: z_used=-1.38 (z1d=+2.12, z5d=+0.26, raw_w=0.05, norm_w=0.04) → contrib=-0.05
  - BDRY: z_used=-1.04 (z1d=-2.21, z5d=+0.71, raw_w=0.05, norm_w=0.04) → contrib=-0.04
- **Missing/Skipped:** None
- **Sovereign Spread factors included:** KR10Y_SPREAD, JP10Y_SPREAD, DE10Y_SPREAD, IL10Y_SPREAD

**Trade Information:**
- 지정학 스트레스 프록시가 평온. 기존 매크로 레짐/리스크 예산 신호를 우선.
- 역사적 위기 패턴 유사도는 낮습니다. 현재는 **Taiwan_Tension** 유형과 가장 가깝지만, 전면적 지정학 쇼크보다는 제한적·국지적 리스크 모니터링 구간으로 해석됩니다.
- **Country ETF Crash?** Yes (EEM, EIS, EWJ, SPY, VXX)
- **Extreme Country Risk:** EEM, EIS, EWJ, SPY, VXX

### ⚡ 7.3) Pseudo Gamma Filter
- **정의:** 옵션 데이터 없이 시장의 감마 환경을 추론
- **주의:** Dealer Gamma Bias 숫자와 Pseudo Gamma State는 서로 다른 레이어

- **Pseudo Gamma State:** 🟡 VOL STRESS TRANSITION
- **Dealer Gamma Bias:** 0.82 (NEUTRAL / transition zone)
- **Bias:** VIX는 높지만 방향성 확정 전
- **Strategy:** 리스크 축소 / 신호 확인

- **Drift Score:** 1 (WEAK DRIFT (노이즈 가능))
- **VIX:** 20.520000457763672
- **SEW:** STABLE / NORMAL

- **🚀 Combo Signal:** 🟢 EARLY FLOW WITHOUT SHOCK

### 🏦 Institutional Flow Engine (v2-minimal)
- **정의:** 기관성 자금이 뉴스 전에 남기는 흔적을 구조적으로 탐지

- **Raw Flow State:** **👀 EARLY TRACE**
- **Transition State:** **FLOW_FADE**
- **Flow Delta:** -3 (prev=6 → current=3)
- **Persistence Days:** 3
- **Transition Note:** 기관성 흐름은 남아 있으나 강도 약화
- **Confidence:** **MEDIUM**
- **Action Bias:** **MONITOR**

- **Drift:** WEAK DRIFT (노이즈 가능) / NEUTRAL / NONE
- **Gamma:** 🟡 VOL STRESS TRANSITION / 🟢 EARLY FLOW WITHOUT SHOCK
- **SEW:** STABLE / NORMAL
- **Positioning (POS_Z):** -0.26
- **Validation Score:** 0 (boost applied: +0)

- **Drivers:**
  - Short-horizon pre-move cluster
  - Gamma transition

### 🎯 8) Incentive Filter (Wall St. Logic)

**핵심 신호:** 장단기차(14.00bp) | 실질금리(2.88%) | DXY(105.46)
*(as of: RealRate: 2026-12-10 / FRED last available)*

❌ **자본이 탈출하는 곳 (Short Incentive):**
고금리(실질금리 2% 상회) 부담으로 인한 리스크 오프 신호

- **Note:** 실질금리와 달러는 자본의 '기회비용'을 결정하는 핵심 유인책입니다.

### 🔍 9) Cause Filter
- **질문:** 무엇이 이 움직임을 만들었는가?
- **핵심 신호:** 금리↓ + 달러↑ + 유가↑ + VIX↓
- **최종 판정:** **매크로 지표 혼조 속 시장 심리 개선 주도**

### 🔄 10) Direction Filter
- **질문:** 오늘 움직임은 ‘노이즈’인가 ‘의미 있는 변화’인가?
- **강도:** US10Y(Strong) / DXY(Strong) / WTI(Mild) / VIX(Strong)
- **판정:** **SIGNIFICANT MOVE (의미 있는 변화)**

### ⏳ 11) Timing Filter
- **질문:** 이 신호는 단기/중기/장기 중 어디에 더 중요하게 작용하는가?
- **가이드:**
  - 금리/달러의 ‘레벨’ 변화는 중기(수 주~수개월) 영향이 더 큼
  - VIX 급등/급락은 단기(수 일~수 주) 심리 변화에 민감
- **Today snapshot:** US10Y(4.981), DXY(105.456), VIX(20.52)

### 🏗️ 12) Structural Filter (v3)
- **질문:** 글로벌 화폐 가치와 에너지 패권 등 '판'의 변화가 있는가?
- **핵심 신호:** US10Y(↓) / DXY(↑) / GOLD(↓) / VIX(↓) / WTI(↑)
- **Meaningful Move Check:** DXY=0.6836007567042559 / GOLD=-0.7163412765781246 / US10Y=-0.45963707967172945 / VIX=-6.000913744941442 / WTI=0.2916488772626152
- **판정:** **NEUTRAL**
- **근거:** 글로벌 매크로 구조의 특이 신호가 감지되지 않음



### 12.5) Growth Sustainability Filter [SHADOW]
- **Score:** 1
- **Label:** FRAGILE_EXPANSION
- **Demand Proxy:** 0
- **Financing:** 0
- **Energy Burden:** 2
- **Policy Capacity:** -1
- **Strategic Interpretation:** Expansion remains possible, but the growth structure is not yet broad or durable. Monitor demand confirmation.
- **Input Check:** US10Y=4.980999946594238, RealYield=2.88, T10Y2Y=0.14, WTI=82.52999877929688, DXY=105.45600128173828, LiquidityDir=DOWN, CreditCalm=True, HY_OAS=3.6, DriftLabel=NEUTRAL, FredAsof=2026-12-10

📌 Shadow Note: This filter is observation-only and does not affect Final Exposure, Phase, or Sector Allocation.




### 12.8) Positioning Stress Filter [SHADOW]

- **Score:** 1
- **Label:** STABLE_BUT_CROWDED
- **Strategic Interpretation:** Positioning is becoming crowded, but market structure remains stable.

**Positioning Notes**
- Term Structure: VIX3M-VIX=1.49 → mild contango
- Short-Term Hedge: VIX9D/VIX=1.02 → neutral short-term hedge
- Gamma Structure: Positive gamma mild
- Positioning: Neutral positioning

📌 Shadow Note: This filter estimates whether current market behavior reflects structural participation or unstable positioning stress (squeeze / unwind / panic). No impact on Final Exposure or Phase, but used as context for Sector Allocation risk controls.



### 12.6) Flow Authenticity Filter [SHADOW]
- **Score:** 2
- **Label:** EARLY_ROTATION
- **Strategic Interpretation:** Participation is emerging, but confirmation remains limited.
- **Breadth / Participation:** -3
- **Breadth Note:** RSP-SPY return spread=-0.39%p → narrow cap-weight leadership
- **Nasdaq Breadth Note:** QQQE-QQQ return spread=-0.68%p → mega-cap concentrated Nasdaq rally
- **Positioning / Gamma:** 1
- **Credit Confirmation:** 2
- **Macro Participation:** 2

📌 Shadow Note: This filter estimates whether upside is driven by real accumulation or short-covering. No impact on Final Exposure, Phase, or Allocation.



### 12.7) Leadership Breadth Filter [SHADOW]
- **Score:** 3
- **Label:** SELECTIVE_EXPANSION
- **Strategic Interpretation:** Leadership is improving selectively, but broad market confirmation remains incomplete.

**Leadership Notes**
- QQQ-SPY spread=0.90%p → growth leadership
- SMH-QQQ spread=1.50%p → semiconductor participation strong
- SOXX-QQQ spread=2.17%p → SOX proxy confirms chip breadth
- IWM-SPY spread=0.09%p → small-cap participation neutral
- XLF-SPY spread=-0.47%p → sector diffusion weak
- XLI-SPY spread=-0.07%p → sector diffusion neutral
- XLY-SPY spread=-0.14%p → sector diffusion neutral

📌 Shadow Note: This filter checks whether leadership is broadening beyond mega-cap tech/AI. No impact on Final Exposure or Phase, but used as context for Sector Allocation risk controls.


### 🧠 13) Narrative Engine (v2 + Risk Budget + Drift)
- **정의:** 구조·심리·크레딧·유동성·국면을 통합해 오늘의 리스크 액션을 결정
- **추가 이유:** 지표는 많지만 전략가는 결국 ‘리스크를 늘릴지/줄일지/유지할지’를 판단해야 하기 때문

- **Structure Bias:** Policy Bias: MIXED (혼조) (WEAK, score=+0.5) | REAL_RATEΔ +0.000 / FCI value=-0.422 (low-frequency) / DXYΔ +0.716 / US10YΔ -0.023 (정상)
- **Sentiment (Fear&Greed):** 35.5119479345257 (NEUTRAL)
- **Credit Calm:** True
- **Liquidity (NET_LIQ):** DOWN (MID)
- **Structural Regime:** UNKNOWN_TRANSITION
- **Operational Phase:** TRANSITION / MIXED (Cap: 65)
- **Macro Tilt:** +0
- **Drift:** WEAK DRIFT (노이즈 가능) / NEUTRAL / NONE
- **Drift Score:** 1
- **Flow Score:** 3
- **Flow Continuity:** TRACE_BUILDING → 👀 EARLY TRACE (FLOW_PERSISTENCE, tilt=+1)
- **Flow Regime Tilt:** +2 / Flow-Gamma Tilt: +0

- **🎯 Final Risk Action:** **REDUCE**
- **Risk Budget (0~100):** **53**
- **Narrative:** 구조=MIXED / 심리=NEUTRAL / 유동성=감소/중간 / 크레딧=안정 / 드리프트=WEAK DRIFT (노이즈 가능) (NEUTRAL) / 수급=-0.26 → Phase=TRANSITION / MIXED

### ⚠ 14) Divergence Monitor (Macro vs Positioning)
- **추가이유:** 시장 가격과 정책 사이의 괴리 및 수급의 '질'을 파악하여 폭발적 반전 가능성 진단
- **핵심질문:** 정책은 이런데 주가는 왜 반대로 가지?(Anomaly) 그 뒤에 숨은 수급 주체(CTA, Dealer)들은 지금 어떤 상태인가?

- **Structure(3번):** `MIXED` | **Price(Regime):** `TRANSITION / MIXED` | **Bucket:** `MIXED` | **VIX:** `20.52`
- **Positioning Data:** Z-Score: `-0.26` (>1.8 시 Run) | Gamma: `0.82` (<0.5 시 Run) | CTA: `-1.0` (추세 변곡점 확인)
- **Status:** **ALIGNED** -> **해석:** 구조와 가격, 수급이 조화를 이루며 추세 유지 중
- **Action Signal:** 🚨 **STAY (포지션 유지)**

### 🎯 15) Volatility-Controlled Exposure (v3.2)
- **정의:** 13번 Risk Budget 실행 브레이크 레이어
- **추가 이유:** 전략 판단(13) 이후 실제 진입 강도를 조절하기 위함

- **Base Risk Budget (13):** 53
- **VIX Level:** 20.52 (STRESS) | **Change:** -6.00%
- **Positioning Layer:** ⚠️ Bearish CTA(-1.0)
- **Brake Drivers:** ⚠️ High VIX, Bearish CTA

- **📊 Recommended Exposure:** **40%**

### 🎨 16) Style Tilt (v1.1)
- **정의:** Macro 구조 기반 스타일 기울기 판단
- **추가 이유:** 같은 Risk-On이라도 어떤 유형의 자산이 유리한지 구분

- **Growth vs Value:** **NEUTRAL**
- **Duration Tilt:** **LONG DURATION FAVORED**
- **Cyclical vs Defensive:** **NEUTRAL**

### 🧩 17) Factor Layer (v1)
- **정의:** 시장을 움직이는 핵심 위험 요인 판별
- **추가 이유:** 자금이 무엇에 민감하게 반응하는지 파악

- **Duration Factor:** LONG DURATION FAVORED
- **Inflation Factor:** NEUTRAL
- **USD Factor:** USD TIGHTENING
- **Credit Factor:** CREDIT SUPPORTIVE

### 🏭 18) Sector Allocation Engine (v3.3)

**Context:** phase=TRANSITION / MIXED / T10Y2Y=0.14 (FLAT / FRAGILE) / VIX=20.52 (VOLATILITY NORMAL) / liquidity=DOWN-MID / credit=True

**Signal Priority:** VOL > LIQ > CURVE > CREDIT > PHASE > FLOW > MOM

**Macro Profile:** BALANCED
**Macro Inputs Debug:** phase=TRANSITION / MIXED / us10y_pct=-0.46% / dxy_pct=+0.68% / wti_pct=+0.29% / vix=20.52 / liq_easy=False / liq_tight=True / credit_calm=True / flow_score=3

**Flow Overlay:** flow_score=3 / flow_state=👀 EARLY TRACE / drift_label=NEUTRAL / gamma=🟡 VOL STRESS TRANSITION

**Overweight:** Consumer Staples, Health Care, Utilities, Communication Services, Energy, Industrials, Materials

**Underweight:** Technology, Real Estate, Consumer Discretionary, Financials

**Scoreboard:**
- Consumer Staples: +2.8  (+2 LIQ, +1 CURVE, +0.5 PHASE, +2 MOM, = +2.8)
- Health Care: +2.8  (+2 LIQ, +1 CURVE, +0.5 PHASE, +2 MOM, = +2.8)
- Utilities: +1.0  (+1 LIQ, +2 MOM, = +1.0)
- Communication Services: +0.6  (+2 MOM, = +0.6)
- Energy: +0.3  (+1 MOM, = +0.3)
- Industrials: +0.3  (+1 MOM, = +0.3)
- Materials: +0.3  (+1 MOM, = +0.3)
- Financials: -0.2  (+1 MOM, = -0.2)
- Consumer Discretionary: -0.4  (-1 LIQ, +1 MOM, = -0.4)
- Real Estate: -0.7  (-1.5 LIQ, +1 MOM, = -0.7)
- Technology: -1.5  (-2 LIQ, -1 MOM, = -1.5)

**Rationale (Why the score exists: 섹터 점수의 핵심 드라이버)**
- OW Consumer Staples: +2: 유동성 긴축 → 방어적 필수소비 선호
- OW Consumer Staples: +1: 플랫 커브(0.14) → 경기 민감도 낮은 섹터 선호
- OW Health Care: +2: 유동성 긴축 → 안정적 현금흐름 선호
- OW Health Care: +1: 플랫 커브(0.14) → 방어/퀄리티 선호
- OW Utilities: +1: 유동성 긴축 → 방어주 버퍼
- OW Utilities: +2: Relative Strength 강세 (vs SPY) → 자금 유입 확인
- OW Communication Services: TACTICAL_MOMENTUM_ONLY → 거시 근거 약하지만 단기 리더십 존재
- OW Communication Services: +2: Relative Strength 강세 (vs SPY) → 자금 유입 확인
- UW Technology: -2: 유동성 긴축 → 고밸류에이션 부담
- UW Technology: -1: Relative Strength 약세 (vs SPY) → 소외 섹터
- UW Real Estate: +1: Relative Strength 강세 (vs SPY) → 자금 유입 확인
- UW Real Estate: -1.5: 유동성 긴축 → 조달비용 상승 부담

**Regime Controller:**
- BALANCED (avg_divergence=+0.51, dispersion=1.33)
- Correlation Break: True / Type=FINANCIALS_WEAK_ON_RATE_RELIEF
- Break Reasons: US10Y ↓ but SPY ↓ | US10Y ↓ but XLF ↓
- Interpretation: 균형 장세 / 강한 방향성보다 선별적 배분 필요

**Divergence / Classification Monitor (Theory vs Flow alignment: 이론과 실제 자금흐름 정렬 여부)**
- Consumer Staples: HIGH_CONVICTION_ALIGNED (theory=+3.5, flow=+1.4, final=+2.8)
- Health Care: HIGH_CONVICTION_ALIGNED (theory=+3.5, flow=+1.4, final=+2.8)
- Communication Services: TACTICAL_MOMENTUM_ONLY (theory=+0.0, flow=+1.4, final=+0.6)
- Energy: TACTICAL_MOMENTUM_ONLY (theory=+0.0, flow=+0.7, final=+0.3)
- Industrials: TACTICAL_MOMENTUM_ONLY (theory=+0.0, flow=+0.7, final=+0.3)
- Materials: TACTICAL_MOMENTUM_ONLY (theory=+0.0, flow=+0.7, final=+0.3)
- Financials: TACTICAL_MOMENTUM_ONLY (theory=+0.0, flow=+0.7, final=-0.2)
- Technology: AVOID (theory=-2.0, flow=-0.7, final=-1.5)

### 💰 18.5) Tactical Asset Allocation (Execution Weight)
- **Strategic Exposure (15):** **40.0%** → **Regime Adjusted:** **40.0%**
- **Exposure Override:** BALANCED → Sector Weight Only (No Exposure Change)

| Sector | Score | Divergence | **Weight in Portfolio** | **Action** |
| :--- | :---: | :---: | :---: | :--- |
| Consumer Staples | +2.8 | ALIGNED | **5.8%** | HOLD |
| Health Care | +2.8 | ALIGNED | **9.7%** | HOLD |
| Utilities | +1.0 | ALIGNED | **2.1%** | HOLD |
| Communication Services | +0.6 | POSITIVE_DIVERGENCE | **0.0%** | NEW |
| Energy | +0.3 | POSITIVE_DIVERGENCE | **0.0%** | NEW |
| Industrials | +0.3 | POSITIVE_DIVERGENCE | **0.0%** | NEW |
| Materials | +0.3 | POSITIVE_DIVERGENCE | **0.0%** | NEW |
| **Cash & Hedge** | - | - | **82.4%** | DEFENSIVE |

- **Allocation Check:** Sector Weights + Cash = **100.0%**
- **Regime Cap Profile:** BALANCED
- **Regime Cap Applied:** None
- **Strategic Cash (15):** 60.0%
- **Tactical Reserve (Cap / Unallocated):** 22.4%


**Deleveraging Priority Preview:**
- 기준: Divergence → Momentum → Score → Current Weight
1. Financials (priority_score=-1.67, score=-0.22, weight=0.0%, div=POSITIVE_DIVERGENCE, mom=0)
2. Utilities (priority_score=-2.52, score=1.03, weight=2.1%, div=ALIGNED, mom=2)
3. Energy (priority_score=-3.14, score=0.28, weight=0.0%, div=POSITIVE_DIVERGENCE, mom=1)
4. Industrials (priority_score=-3.14, score=0.28, weight=0.0%, div=POSITIVE_DIVERGENCE, mom=1)
5. Materials (priority_score=-3.14, score=0.28, weight=0.0%, div=POSITIVE_DIVERGENCE, mom=1)

**Leveraging Priority Preview:**
- 기준: Score → Momentum → Positive Divergence
1. Consumer Staples (priority_score=7.75, score=2.75, weight=5.8%, div=ALIGNED, mom=2)
2. Health Care (priority_score=7.75, score=2.75, weight=9.7%, div=ALIGNED, mom=2)
3. Communication Services (priority_score=4.57, score=0.57, weight=0.0%, div=POSITIVE_DIVERGENCE, mom=2)
4. Utilities (priority_score=4.03, score=1.03, weight=2.1%, div=ALIGNED, mom=2)
5. Energy (priority_score=2.78, score=0.28, weight=0.0%, div=POSITIVE_DIVERGENCE, mom=1)

### 🧬 19) Execution Layer (ETF Mapping)

| Sector | ETF | Weight | Action | Divergence | Classification |
| :--- | :---: | :---: | :--- | :--- | :--- |
| Consumer Staples | XLP | 5.8% | ACCUMULATE | ALIGNED | HIGH_CONVICTION_ALIGNED |
| Health Care | XLV | 9.7% | ACCUMULATE | ALIGNED | HIGH_CONVICTION_ALIGNED |
| Utilities | XLU | 2.1% | MICRO | ALIGNED | ALIGNED |


### 🧬 19.5) Execution / Style Translation Layer
- **Implementation Focus:** Environment-Aware Stock Types

**Execution Notes:**
- Early flow trace → maintain leaders, wait for confirmation before broadening.
- Exposure below 45% → defensive execution; cash remains strategic asset.

**Preferred Company Traits:**
- High Free Cash Flow generators
- Net cash or low leverage balance sheets
- Stable margins / pricing power
- Low to mid beta exposure
- RAROC-friendly profile
- Leaders with improving breadth confirmation
- Smaller position sizes with strict risk budget discipline

**Risk Control / Avoid:**
- Negative FCF / cash-burn models
- High leverage / refinancing-dependent names
- Long-duration, high-multiple growth
- Broad beta expansion before confirmation

---


---

## 🌐 Country ETF Risk Monitor

### BND
- **Crash?** False
- **Risk Level:** NORMAL
- **Z-Score (1d):** -0.08171745490948519
- **Z-Score (5d):** 0.84418228990061

### EEM
- **Crash?** True
- **Risk Level:** EXTREME
- **Z-Score (1d):** -0.5969896826428536
- **Z-Score (5d):** -0.7854078835087378

### EIS
- **Crash?** True
- **Risk Level:** EXTREME
- **Z-Score (1d):** -0.4023590951317544
- **Z-Score (5d):** -0.5879755679107451

### EMB
- **Crash?** False
- **Risk Level:** NORMAL
- **Z-Score (1d):** -0.17376514096289042
- **Z-Score (5d):** 0.9163169183791359

### EWJ
- **Crash?** True
- **Risk Level:** EXTREME
- **Z-Score (1d):** -0.663195534134179
- **Z-Score (5d):** -0.8386115231496325

### FXI
- **Crash?** False
- **Risk Level:** NORMAL
- **Z-Score (1d):** -0.09280997837747311
- **Z-Score (5d):** 0.2514417881029197

### GLD
- **Crash?** False
- **Risk Level:** NORMAL
- **Z-Score (1d):** -1.3036734700441672
- **Z-Score (5d):** 0.4423161030474304

### SPY
- **Crash?** True
- **Risk Level:** EXTREME
- **Z-Score (1d):** -0.5393870278601208
- **Z-Score (5d):** -1.027116392804166

### VXX
- **Crash?** True
- **Risk Level:** EXTREME
- **Z-Score (1d):** 0.10357343388613524
- **Z-Score (5d):** 0.4476083085263688
