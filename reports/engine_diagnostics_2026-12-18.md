# ENGINE DIAGNOSTICS
**Date:** 2026-12-18
**Data as of:** 2026-12-17

## ⚡ Strategic War Room (통합 대응)
> **시스템 상태: 🚨 ALERT**
> **판단 요약: 데드맨 스위치 발동 / 자산 보호 모드 강제 전환**

### 🕓 Intraday Historical Trigger Log
- [2026-12-18 15:28:30 KST] ALERT | SEW=DEADMAN | EVENT=NORMAL | credit=CREDIT_WATCH(3.89%) | flow=FLOW_FADE -> TRACE_BUILDING | flow_delta=4 | persistence=9 | flow_alert=TRACE_BUILDING | PortfolioAction=NONE | Cross-Asset Shock spike=2, extreme=0 | spike=2 extreme=0 | corr_break=NO | email=YES | z={'SPY': 3.1800394053289063, 'QQQ': 3.253580052790196, 'VIX': 1.9362465609462252, 'DXY': 2.338218632921258, 'WTI': -0.399721991085171}
👉 해석: 오늘 장중 HARD DEADMAN 이벤트가 발생했으며, 현재도 자산 보호 모드가 유지 중입니다.

### 🎯 Exposure Framework
- **Base Exposure (전략 기준): 59%**
- **Final Exposure (실행 기준): 0%**

- **Portfolio Stance:** EXIT / 0%

- **[14번 구조·수급 괴리]:** 🚨 **ALIGNED** -> **해석:** 구조와 가격, 수급이 조화를 이루며 추세 유지 중
### 🟢 Current SEW Status
- **SEW:** DEADMAN | 🚨 SEW HARD DEADMAN — 장중 실시간 이상징후 감지. 평소 시장 범위를 벗어난 움직임이 관측되고 있습니다. 금일 시장 변동성과 포지션 리스크에 주의하십시오. SEW는 총노출을 직접 변경하지 않습니다.
- **Event Type:** NORMAL → 정상 상태 / 구조적 리스크 없음
- **Spike Monitor:** Spike 2 / Extreme 0
- **Current Reason:** Cross-Asset Shock spike=2, extreme=0

- **[15번 데드맨]:** 🚨 ACTIVATED
- **[14번 수급 시그널]:** 🚨 **STAY (포지션 유지)**

### 🔬 Structural Layer (12.5~12.8)
- **Structural Layer:**
  - Growth Sustainability → **FRAGILE_EXPANSION** (Expansion remains possible, but the growth structure is not yet broad or durable. Monitor demand confirmation.)
  - Flow Authenticity → **EARLY_ROTATION** (Participation is emerging, but confirmation remains limited.)
  - Leadership Breadth → **CONCENTRATED_LEADERSHIP** (Leadership remains concentrated, with limited confirmation beyond key growth or mega-cap areas.)
  - Positioning Stress → **STABLE_BUT_CROWDED** (Positioning is becoming crowded, but market structure remains stable.)

## 🎯 Final Decision (War Room Override)
- **Final Action:** **EXIT**
- **Final Exposure:** **0%**
- **Base Context:** phase=RISK-ON / REFLATION / narrative=INCREASE / base_exposure=59%
- **SEW:** DEADMAN / NORMAL
- **Divergence:** ALIGNED / **STAY (포지션 유지)**
- **Drift:** 🔥 EXTREME DRIFT / NEUTRAL / NONE / score=8
- **Flow:** ⚡ BUILDING / score=6
- **Gamma:** 🔴 NEGATIVE GAMMA
- **Tactical Action:** ADD / MEDIUM (20~40%) / MEDIUM-HIGH
- **Positioning:** pos_z=-0.22
- **Warning Score:** 4 (6.5 상관관계 붕괴, 6.6 섹터 상관관계 붕괴)
- **Tactical Why:** Flow building confirmed + gamma turning + no shock
- **Why:** SEW DEADMAN 발동 → 즉시 EXIT / 익스포저 0% → 상위 레이어(SEW/Divergence)가 Narrative보다 우선 → Warning Score 3+ → 공격적 확장 금지 / 총노출 추가 감산 없이 방어적 배분 → Tactical=ADD / Flow=⚡ BUILDING(6) / Drift=🔥 EXTREME DRIFT(8) / Gamma=🔴 NEGATIVE GAMMA → Tactical ADD → 상위 리스크 조건 미충족, 최종판단에는 보수 반영

### 🚩 Market Regime Status
- **국면 전환 감지:** 🚨 **TRANSITION / MIXED (전환·혼조)** → **RISK-ON / REFLATION**
- **Structural Regime:** **REFLATION**

---

## 📊 Daily Macro Signals

- **미국 10년물 금리**: 4.971  (+1.55% vs 4.895)
- **달러 인덱스**: 106.050  (-0.53% vs 106.620)
- **WTI 유가**: 81.510  (+4.05% vs 78.340)
- **변동성 지수 (VIX)**: 20.380 (-14.26% vs 23.770)
- **원/달러 환율**: 1353.200  (+0.92% vs 1340.890)

---

## 🧭 Strategist Commentary (Seyeon’s Filters)

### 🧩 1) Market Regime Filter
- **정의:** 지금 어떤 장(場)인지 판단하는 *시장 국면 필터*
- **추가 이유:** 같은 지표도 ‘국면’에 따라 의미가 완전히 달라지기 때문

- **VIX 레벨:** 20.38 → **High (Risk-off bias)**
- **핵심 조합(전일 대비 방향):** US10Y(↑) / DXY(↓) / VIX(↓)
- **판정:** **RISK-ON / REFLATION | Flow:  (Flow Weak)**
- **근거:** 금리↓ + 달러↓ + VIX↓ → 위험자산 선호/유동성 기대

### 💧 2) Liquidity Filter (Enhanced)
- **질문:** 시장에 새 돈이 들어오는가, 말라가는가?
- **추가 이유:** US10Y/DXY/VIX는 ‘시장의 기대’를 보여주고, FCI는 ‘현실의 압박’을, Real Rates는 ‘위험을 감수할 유인’을 보여준다.

- **기대(가격) 신호:** US10Y(↑) / DXY(↓) / VIX(↓)
- **현실(FCI):** value=-0.433 / level=EASY (완화) / update=low-frequency | as of: 2026-12-18 (latest available)
- **유인(Real Rates):** value=2.810 / level=RESTRICTIVE (유인↓) / dir(→) | as of: 2026-12-18 (latest available)
- **판정:** **LIQUIDITY MIXED / FRAGILE (혼조·취약)**
- **근거:** 기대(가격)와 현실(FCI)/유인(실질금리) 정렬이 불완전
- **Note:** FCI는 저빈도 금융환경 프록시로 level 중심 해석, Real Rates는 영업일 기준 변화 방향을 함께 반영함

### 🏛️ 3) Policy Filter (with Expectations)
- **질문:** 중앙은행·정책 환경은 완화인가, 긴축인가?

- **가격(현재) 신호:** US10Y(↑) / DXY(↓) / VIX(↓)
- **Policy Bias: MIXED (혼조) (WEAK, score=-0.5) | REAL_RATEΔ +0.000 / FCI value=-0.433 (low-frequency) / DXYΔ -0.570 / US10YΔ +0.076**
- **Expectations: dict received.**

- **판정:** **POLICY MIXED (정책 신호 혼조)**
- **근거:** 금리/달러/변동성 신호가 완전히 정렬되지 않음
- **한줄요약 ~~** 구조=MIXED (혼조)(WEAK)는 참고, 가격=POLICY MIXED (정책 신호 혼조) 중심 → 최종 POLICY MIXED (정책 신호 혼조)

### 🧰 4) Fed Plumbing Filter (TGA/RRP/Net Liquidity)
- **질문:** 시장의 ‘달러 체력’은 늘고 있나, 줄고 있나?
- **추가 이유:** 금리·달러가 안정적이어도 유동성이 빠지면 리스크 자산은 쉽게 흔들릴 수 있음
- **Liquidity as of:** 2026-12-16 (FRED latest)
- **NET_LIQ level:** 5899993.1
- **TGA level:** 849676.0
- **RRP level:** 9.871
- **방향(전일 대비):** TGA(↓) / RRP(↑) / NET_LIQ(↑)
- **판정:** **LIQUIDITY SUPPORTIVE (완만한 유동성 우호)**
- **근거:** Net Liquidity↑ → 시장 내 달러 여력 개선
- **Note:** TGA/RRP/WALCL은 매일 갱신되지 않을 수 있어, 리포트에는 ‘최근 available 값’을 반영함

### 🌡️ 4.2) High Yield Spread Filter (HY OAS)
- **질문:** 시장 공포의 ‘온도’는 올라가고 있나, 내려가고 있나?
- **추가 이유:** HYG/LQD가 ‘방향’이라면, HY Spread는 ‘강도(얼마나 무서워하는지)’를 보여줌
- **Spread as of:** 2026-12-16 (FRED latest)
- **HY_OAS level:** 3.89% → **WARM (경계)**
- **방향(전일 대비):** HY_OAS(↓) / -0.51%
- **판정:** **CREDIT WATCH**
- **근거:** 스프레드 상승 구간 진입 → 리스크 프리미엄 확대 가능 / 스프레드가 좁혀지는 중 → 공포 온도 완화
- **Note:** HY OAS는 매일 갱신되지 않을 수 있어, ‘최근 available 값’을 반영함

### 🧾 4.5) Credit Stress Filter (HYG vs LQD)
- **질문:** 크레딧 시장이 먼저 ‘리스크오프’를 말하고 있는가?
- **추가 이유:** HYG가 LQD보다 약해지면, 시장이 ‘위험을 감수할 이유가 없다’고 판단하기 시작했을 가능성
- **방향(전일 대비):** HYG(↑) / LQD(↓)
- **HYG:** today 76.260 / prev 76.080 / pct 0.24%
- **LQD:** today 103.450 / prev 103.650 / pct -0.19%
- **판정:** **CREDIT RISK-ON (risk appetite improving)**
- **근거:** 하이일드 강세(HYG↑) + 우량채 약세/보합(LQD→/↓) → 위험선호 회복 가능

### 📌 5) Directional Signals (Legacy Filters)
**추가 이유:** 개별 자산의 단기 방향성과 노이즈 강도를 구분해 과도한 해석을 방지하기 위함
- 미국 금리(US10Y) **(Strong, +1.55%)** → 완화 기대 약화/금리 부담
- DXY **(Strong, -0.53%)** → 달러 약세/리스크 선호
- WTI **(Strong, +4.05%)** → 인플레 재자극 가능성
- VIX **(Strong, -14.26%)** → 심리 개선/리스크온
- 원/달러(USDKRW) **(Strong, +0.92%)** → 원화 약세/수급 부담
- HYG (High Yield ETF) **(Mild, +0.24%)** → 크레딧 위험선호↑
- LQD (IG Bond ETF) **(Mild, -0.19%)** → 우량채 약세(리스크온 성향)

### 🧩 6) Cross-Asset Filter (자산군 연쇄 반응 분석)
- **추가 이유:** 단일 지표의 노이즈를 제거하고, 매크로 충격이 자산군 전반으로 확산되는 **전이 경로(Transmission Path)**를 파악하기 위함

- **금리 상승(US10Y↑)** → 실질 금리 압박 → 달러 강세(DXY↑) 유도: **신흥국 자본 유출 및 고밸류 성장주 할인율 부담 증가**
- **변동성 하락(VIX↓)** → 심리 개선(Risk-On): **자산군 전반의 위험 수용 여력(Risk Appetite) 회복 및 랠리 지속 가능성**
- **유가 상승(WTI↑)** → 기대 인플레이션 자극: **제조/운송업 비용 부담 가중 및 중앙은행의 긴축 유지 명분 강화**

> **[Strategic Note]:** 위 연쇄 반응이 역사적 상관관계에서 벗어날 경우, **6.5) Correlation Break Monitor**를 통해 국면 전환 여부를 정밀 판별함

### 🌊 Drift Monitor (v4)
- **정의:** 누적 흐름 + ATR 기반 강도 감지

- **SPY:** 🟢 UP | Short-term: SHORT UP | 1D=+3.30% / 5D=+2.22% | Strength: MEDIUM
- **WTI:** 🟡 PULLBACK | Short-term: MIXED | 1D=-1.18% / 5D=+4.34% | Strength: MEDIUM
- **DXY:** 🟡 PULLBACK | Short-term: SHORT DOWN | 1D=-0.22% / 5D=+0.29% | Strength: LOW
- **GOLD:** 🔴 DOWN | Short-term: SHORT UP | 1D=-1.06% / 5D=-1.30% | Strength: LOW

- **Drift Score:** 8
- **State:** **🔥 EXTREME DRIFT**
- **Label:** NEUTRAL
- **SEW Combo Signal:** NONE

- **Market Drift Summary:**
  - Equity (SPY): 🟢 UP / SHORT UP
  - Oil (WTI): 🟡 PULLBACK / MIXED
  - Dollar (DXY): 🟡 PULLBACK / SHORT DOWN
  - Gold (GOLD): 🔴 DOWN / SHORT UP

- **Drivers:**
  - SPY positive drift
  - Credit supports risk
  - Sector breadth expanding
  - Strong SPY continuation
  - Broad cyclical leadership
  - Dollar not restrictive

### ⚠ 6.5) Correlation Break Monitor
Correlation Break Detected:
- US10Y ↑ but Technology ↑
- US10Y ↑ but SPY ↑

So What?
- 결론: **공식이 깨진 구간** → 총노출 추가 감산보다 **추격 자제 + 퀄리티/리더 중심 배분**

### ⚠ 6.6) Sector Correlation Break Monitor
Correlation Break Detected:
- US10Y ↑ but XLRE ↑
- US10Y ↑ but XLK ↑

So What?
- 결론: **섹터 ‘공식’이 깨진 구간** → 총노출 추가 감산보다 **섹터 배분 보수화 + 리더 중심**

### 🧩 7) Risk Exposure Filter (숨은 리스크 분석)
- **추가 이유:** 숫자는 괜찮아 보여도 그 뒤에 숨은 리스크를 식별하기 위함

- **VIX 하락(VIX↓)** → 심리 안정: 리스크 수용 여력 개선
- **금리 상승(US10Y↑)** → 할인율 부담/유동성 압박 가능
- **달러 약세(DXY↓)** → 위험자산 선호/신흥국 부담 완화 가능
- **유가 상승(WTI↑)** → 인플레 압력/실질소득 부담 가능

### 🛰️ 7.2) Geopolitical Early Warning Monitor (FX/Commodities Composite)
- **Geo Stress Score (z-composite):** **+0.32**  *(Level: NORMAL)*
- **Coverage:** 100% *(used weight: 1.30 / defined weight: 1.30)*
- **3D Avg Score:** +0.33
- **Geo Momentum:** -0.01 *(Status: FLAT)*

**Historical Pattern Match (Cosine Similarity):**
- **Closest Historical Match:** Red_Sea
- **Cosine Similarity Score:** 0.385
- **Similarity Signal:** Weak Historical Match
- **Top Similarity Matches:**
  - Red_Sea: 0.385
  - Israel_2023: 0.331
  - Taiwan_Tension: 0.317
- **Top Drivers:**
  - USDCNH: z_used=+2.02 (z1d=+1.57, z5d=+2.69, raw_w=0.18, norm_w=0.14) → contrib=+0.28
  - VIX: z_used=-1.18 (z1d=-1.13, z5d=-1.27, raw_w=0.18, norm_w=0.14) → contrib=-0.16
  - GOLD: z_used=+1.16 (z1d=+1.73, z5d=+0.31, raw_w=0.12, norm_w=0.09) → contrib=+0.11
  - EEM: z_used=-1.18 (z1d=+1.54, z5d=+0.64, raw_w=0.10, norm_w=0.08) → contrib=-0.09
- **Missing/Skipped:** None
- **Sovereign Spread factors included:** KR10Y_SPREAD, JP10Y_SPREAD, DE10Y_SPREAD, IL10Y_SPREAD

**Trade Information:**
- 지정학 스트레스 프록시가 평온. 기존 매크로 레짐/리스크 예산 신호를 우선.
- 역사적 위기 패턴 유사도는 낮습니다. 현재는 **Red_Sea** 유형과 가장 가깝지만, 전면적 지정학 쇼크보다는 제한적·국지적 리스크 모니터링 구간으로 해석됩니다.
- **Country ETF Crash?** No (BND, EEM, EIS, EMB, EWJ, FXI, GLD, SPY, VXX)

### ⚡ 7.3) Pseudo Gamma Filter
- **정의:** 옵션 데이터 없이 시장의 감마 환경을 추론
- **주의:** Dealer Gamma Bias 숫자와 Pseudo Gamma State는 서로 다른 레이어

- **Pseudo Gamma State:** 🔴 NEGATIVE GAMMA
- **Dealer Gamma Bias:** 0.80 (NEUTRAL / transition zone)
- **Bias:** Trend acceleration / 변동성 확대
- **Strategy:** 추세 추종 / 빠른 대응

- **Drift Score:** 8 (🔥 EXTREME DRIFT)
- **VIX:** 20.3799991607666
- **SEW:** DEADMAN / NORMAL

- **🚀 Combo Signal:** 🚨 SHOCK + NEGATIVE GAMMA → 폭발 구간

### 🏦 Institutional Flow Engine (v2-minimal)
- **정의:** 기관성 자금이 뉴스 전에 남기는 흔적을 구조적으로 탐지

- **Raw Flow State:** **⚡ BUILDING**
- **Transition State:** **CONFIRMED_FLOW**
- **Flow Delta:** +0 (prev=6 → current=6)
- **Persistence Days:** 9
- **Transition Note:** 기관성 흐름이 높은 강도로 확인
- **Confidence:** **MEDIUM-HIGH**
- **Action Bias:** **WATCHLIST**

- **Drift:** 🔥 EXTREME DRIFT / NEUTRAL / NONE
- **Gamma:** 🔴 NEGATIVE GAMMA / 🚨 SHOCK + NEGATIVE GAMMA → 폭발 구간
- **SEW:** DEADMAN / NORMAL
- **Positioning (POS_Z):** -0.22
- **Validation Score:** 3 (boost applied: +2)

- **Drivers:**
  - Drift strong
  - Gamma acceleration regime
  - Cross-asset risk participation
  - Credit confirms risk appetite
  - Leadership breadth expanding

### 🎯 8) Incentive Filter (Wall St. Logic)

**핵심 신호:** 장단기차(18.00bp) | 실질금리(2.81%) | DXY(106.05)
*(as of: RealRate: 2026-12-18 / FRED last available)*

❌ **자본이 탈출하는 곳 (Short Incentive):**
고금리(실질금리 2% 상회) 부담으로 인한 리스크 오프 신호

- **Note:** 실질금리와 달러는 자본의 '기회비용'을 결정하는 핵심 유인책입니다.

### 🔍 9) Cause Filter
- **질문:** 무엇이 이 움직임을 만들었는가?
- **핵심 신호:** 금리↑ + 달러↓ + 유가↑ + VIX↓
- **최종 판정:** **비용 상승형 물가 부담 및 경기 둔화 우려 반영**

### 🔄 10) Direction Filter
- **질문:** 오늘 움직임은 ‘노이즈’인가 ‘의미 있는 변화’인가?
- **강도:** US10Y(Strong) / DXY(Strong) / WTI(Strong) / VIX(Strong)
- **판정:** **SIGNIFICANT MOVE (의미 있는 변화)**

### ⏳ 11) Timing Filter
- **질문:** 이 신호는 단기/중기/장기 중 어디에 더 중요하게 작용하는가?
- **가이드:**
  - 금리/달러의 ‘레벨’ 변화는 중기(수 주~수개월) 영향이 더 큼
  - VIX 급등/급락은 단기(수 일~수 주) 심리 변화에 민감
- **Today snapshot:** US10Y(4.971), DXY(106.050), VIX(20.38)

### 🏗️ 12) Structural Filter (v3)
- **질문:** 글로벌 화폐 가치와 에너지 패권 등 '판'의 변화가 있는가?
- **핵심 신호:** US10Y(↑) / DXY(↓) / GOLD(↑) / VIX(↓) / WTI(↑)
- **Meaningful Move Check:** DXY=-0.5346085913906915 / GOLD=2.6327373733815738 / US10Y=1.5526090688290817 / VIX=-14.261679561263282 / WTI=4.046471721376134
- **판정:** **NEUTRAL**
- **근거:** 글로벌 매크로 구조의 특이 신호가 감지되지 않음



### 12.5) Growth Sustainability Filter [SHADOW]
- **Score:** 4
- **Label:** FRAGILE_EXPANSION
- **Demand Proxy:** -1
- **Financing:** 0
- **Energy Burden:** 2
- **Policy Capacity:** 3
- **Strategic Interpretation:** Expansion remains possible, but the growth structure is not yet broad or durable. Monitor demand confirmation.
- **Input Check:** US10Y=4.9710001945495605, RealYield=2.81, T10Y2Y=0.18, WTI=81.51000213623047, DXY=106.05000305175781, LiquidityDir=UP, CreditCalm=True, HY_OAS=3.89, DriftLabel=NEUTRAL, FredAsof=2026-12-17

📌 Shadow Note: This filter is observation-only and does not affect Final Exposure, Phase, or Sector Allocation.




### 12.8) Positioning Stress Filter [SHADOW]

- **Score:** 1
- **Label:** STABLE_BUT_CROWDED
- **Strategic Interpretation:** Positioning is becoming crowded, but market structure remains stable.

**Positioning Notes**
- Term Structure: VIX3M-VIX=1.63 → mild contango
- Short-Term Hedge: VIX9D/VIX=0.96 → neutral short-term hedge
- Gamma Structure: Positive gamma mild
- Positioning: Neutral positioning

📌 Shadow Note: This filter estimates whether current market behavior reflects structural participation or unstable positioning stress (squeeze / unwind / panic). No impact on Final Exposure or Phase, but used as context for Sector Allocation risk controls.



### 12.6) Flow Authenticity Filter [SHADOW]
- **Score:** 2
- **Label:** EARLY_ROTATION
- **Strategic Interpretation:** Participation is emerging, but confirmation remains limited.
- **Breadth / Participation:** -3
- **Breadth Note:** RSP-SPY return spread=-1.57%p → narrow cap-weight leadership
- **Nasdaq Breadth Note:** QQQE-QQQ return spread=-1.08%p → mega-cap concentrated Nasdaq rally
- **Positioning / Gamma:** 1
- **Credit Confirmation:** 2
- **Macro Participation:** 2

📌 Shadow Note: This filter estimates whether upside is driven by real accumulation or short-covering. No impact on Final Exposure, Phase, or Allocation.



### 12.7) Leadership Breadth Filter [SHADOW]
- **Score:** -1
- **Label:** CONCENTRATED_LEADERSHIP
- **Strategic Interpretation:** Leadership remains concentrated, with limited confirmation beyond key growth or mega-cap areas.

**Leadership Notes**
- QQQ-SPY spread=1.15%p → growth leadership
- SMH-QQQ spread=3.87%p → semiconductor participation strong
- SOXX-QQQ spread=4.27%p → SOX proxy confirms chip breadth
- IWM-SPY spread=-0.83%p → small-cap lag, narrow leadership risk
- XLF-SPY spread=-1.27%p → sector diffusion weak
- XLI-SPY spread=-1.10%p → sector diffusion weak
- XLY-SPY spread=-1.51%p → sector diffusion weak

📌 Shadow Note: This filter checks whether leadership is broadening beyond mega-cap tech/AI. No impact on Final Exposure or Phase, but used as context for Sector Allocation risk controls.


### 🧠 13) Narrative Engine (v2 + Risk Budget + Drift)
- **정의:** 구조·심리·크레딧·유동성·국면을 통합해 오늘의 리스크 액션을 결정
- **추가 이유:** 지표는 많지만 전략가는 결국 ‘리스크를 늘릴지/줄일지/유지할지’를 판단해야 하기 때문

- **Structure Bias:** Policy Bias: MIXED (혼조) (WEAK, score=-0.5) | REAL_RATEΔ +0.000 / FCI value=-0.433 (low-frequency) / DXYΔ -0.570 / US10YΔ +0.076 (정상)
- **Sentiment (Fear&Greed):** 37.80711597474492 (NEUTRAL)
- **Credit Calm:** True
- **Liquidity (NET_LIQ):** UP (MID)
- **Structural Regime:** REFLATION
- **Operational Phase:** RISK-ON / REFLATION (Cap: 85)
- **Macro Tilt:** +6
- **Drift:** 🔥 EXTREME DRIFT / NEUTRAL / NONE
- **Drift Score:** 8
- **Flow Score:** 6
- **Flow Continuity:** TRACE_BUILDING → ⚡ BUILDING (FLOW_PERSISTENCE, tilt=+1)
- **Flow Regime Tilt:** +3 / Flow-Gamma Tilt: +0

- **🎯 Final Risk Action:** **INCREASE**
- **Risk Budget (0~100):** **78**
- **Narrative:** 구조=MIXED / 심리=NEUTRAL / 유동성=증가/중간 / 크레딧=안정 / 드리프트=🔥 EXTREME DRIFT (NEUTRAL) / 수급=-0.22 → Phase=RISK-ON / REFLATION

### ⚠ 14) Divergence Monitor (Macro vs Positioning)
- **추가이유:** 시장 가격과 정책 사이의 괴리 및 수급의 '질'을 파악하여 폭발적 반전 가능성 진단
- **핵심질문:** 정책은 이런데 주가는 왜 반대로 가지?(Anomaly) 그 뒤에 숨은 수급 주체(CTA, Dealer)들은 지금 어떤 상태인가?

- **Structure(3번):** `MIXED` | **Price(Regime):** `RISK-ON` | **Bucket:** `RISK-ON` | **VIX:** `20.38`
- **Positioning Data:** Z-Score: `-0.22` (>2.2 시 Run) | Gamma: `0.80` (<0.5 시 Run) | CTA: `-1.0` (추세 변곡점 확인)
- **Status:** **ALIGNED** -> **해석:** 구조와 가격, 수급이 조화를 이루며 추세 유지 중
- **Action Signal:** 🚨 **STAY (포지션 유지)**

### 🎯 15) Volatility-Controlled Exposure (v3.2)
- **정의:** 13번 Risk Budget 실행 브레이크 레이어
- **추가 이유:** 전략 판단(13) 이후 실제 진입 강도를 조절하기 위함

- **Base Risk Budget (13):** 78
- **VIX Level:** 20.38 (STRESS) | **Change:** -14.26%
- **Positioning Layer:** ⚠️ Bearish CTA(-1.0)
- **Brake Drivers:** ⚠️ High VIX, Bearish CTA

- **📊 Recommended Exposure:** **59%**

### 🎨 16) Style Tilt (v1.1)
- **정의:** Macro 구조 기반 스타일 기울기 판단
- **추가 이유:** 같은 Risk-On이라도 어떤 유형의 자산이 유리한지 구분

- **Growth vs Value:** **VALUE TILT**
- **Duration Tilt:** **SHORT DURATION FAVORED**
- **Cyclical vs Defensive:** **CYCLICAL (ENERGY) BIAS**

### 🧩 17) Factor Layer (v1)
- **정의:** 시장을 움직이는 핵심 위험 요인 판별
- **추가 이유:** 자금이 무엇에 민감하게 반응하는지 파악

- **Duration Factor:** SHORT DURATION FAVORED
- **Inflation Factor:** INFLATION PRESSURE
- **USD Factor:** USD EASING
- **Credit Factor:** CREDIT SUPPORTIVE

### 🏭 18) Sector Allocation Engine (v3.3)

**Context:** phase=RISK-ON / REFLATION / T10Y2Y=0.18 (FLAT / FRAGILE) / VIX=20.38 (VOLATILITY NORMAL) / liquidity=UP-MID / credit=True

**Signal Priority:** VOL > LIQ > CURVE > CREDIT > PHASE > FLOW > MOM

**Macro Profile:** DISINFLATION_RISK_ON
**Macro Inputs Debug:** phase=RISK-ON / REFLATION / us10y_pct=+1.55% / dxy_pct=-0.53% / wti_pct=+4.05% / vix=20.38 / liq_easy=True / liq_tight=False / credit_calm=True / flow_score=6

**Flow Overlay:** flow_score=6 / flow_state=⚡ BUILDING / drift_label=NEUTRAL / gamma=🔴 NEGATIVE GAMMA
**Flow Notes:** NEUTRAL + FLOW ACTIVE → XLK/XLI 소폭 가점

**Overweight:** Consumer Discretionary, Industrials, Communication Services, Consumer Staples, Health Care, Real Estate, Financials

**Underweight:** Technology, Energy, Utilities

**Scoreboard:**
- Consumer Discretionary: +1  (+1.5 LIQ, +1 PHASE, +1 MOM, = +1)
- Industrials: +0.9  (+1.5 LIQ, +0.5 FLOW, +1 MOM, = +0.9)
- Communication Services: +0.8  (+0.5 PHASE, +2 MOM, = +0.8)
- Consumer Staples: +0.7  (+1 CURVE, +1 MOM, = +0.7)
- Health Care: +0.7  (+1 CURVE, +1 MOM, = +0.7)
- Real Estate: +0.5  (+2 MOM, = +0.5)
- Financials: +0.2  (+1 LIQ, = +0.2)
- Utilities: -0.1  (-1 LIQ, -0.5 PHASE, +2 MOM, = -0.1)
- Energy: -0.3  (-1 MOM, = -0.3)
- Technology: -0.8  (+2 LIQ, +1.5 PHASE, +0.5 FLOW, -1 MOM, = -0.8)

**Rationale (Why the score exists: 섹터 점수의 핵심 드라이버)**
- OW Consumer Discretionary: FLOW_WEAK → 이론상 우호하나 실제 자금 유입 확인 부족
- OW Consumer Discretionary: +1.5: 유동성 완화 → 소비 민감주 우호
- OW Consumer Discretionary: +1: Disinflation Risk-On → 소비 베타 우호
- OW Industrials: +1.5: 유동성 완화 → 경기민감 회복
- OW Industrials: +0.5: Flow Overlay → 경기민감 확인용 가점
- OW Communication Services: TACTICAL_MOMENTUM_ONLY → 거시 근거 약하지만 단기 리더십 존재
- OW Communication Services: +0.5: Disinflation Risk-On → 플랫폼/성장 섹터 우호
- OW Communication Services: +2: Relative Strength 강세 (vs SPY) → 자금 유입 확인
- OW Consumer Staples: +1: 플랫 커브(0.18) → 경기 민감도 낮은 섹터 선호
- OW Consumer Staples: +1: Relative Strength 강세 (vs SPY) → 자금 유입 확인
- UW Technology: THEORY_TRAP → 거시/이론 우호 대비 실제 자금흐름 및 상대강도 약세
- UW Technology: +2: 유동성 완화 → 성장주/베타 우호
- UW Technology: +1.5: Disinflation Risk-On → 성장주/장기 듀레이션 우호

**Regime Controller:**
- DISLOCATION (avg_divergence=-0.33, dispersion=1.70)
- Correlation Break: True / Type=UNCLASSIFIED_SECTOR_BREAK
- Break Reasons: US10Y ↑ but Technology ↑ | US10Y ↑ but SPY ↑ | US10Y ↑ but XLRE ↑ | US10Y ↑ but XLK ↑
- Interpretation: 섹터별 괴리가 큰 불안정 장세 → 포지션 축소와 리더 섹터 검증 필요

**Divergence / Classification Monitor (Theory vs Flow alignment: 이론과 실제 자금흐름 정렬 여부)**
- Consumer Discretionary: FLOW_WEAK (theory=+2.5, flow=+0.7, final=+1.0)
- Communication Services: TACTICAL_MOMENTUM_ONLY (theory=+0.5, flow=+1.4, final=+0.8)
- Real Estate: TACTICAL_MOMENTUM_ONLY (theory=+0.0, flow=+1.4, final=+0.5)
- Materials: NEUTRAL (theory=+0.0, flow=+0.0, final=+0.0)
- Technology: THEORY_TRAP (theory=+3.5, flow=-0.6, final=-0.8)

### 💰 18.5) Tactical Asset Allocation (Execution Weight)
- **Strategic Exposure (15):** **59.0%** → **Regime Adjusted:** **59.0%**
- **Exposure Override:** DISLOCATION → Sector Weight Only (No Exposure Change)

| Sector | Score | Divergence | **Weight in Portfolio** | **Action** |
| :--- | :---: | :---: | :---: | :--- |
| Industrials | +0.9 | ALIGNED | **0.0%** | NEW |
| Communication Services | +0.8 | POSITIVE_DIVERGENCE | **0.0%** | NEW |
| Consumer Staples | +0.7 | ALIGNED | **5.8%** | HOLD |
| Health Care | +0.7 | ALIGNED | **9.7%** | HOLD |
| Financials | +0.2 | ALIGNED | **0.0%** | NEW |
| **Cash & Hedge** | - | - | **82.4%** | DEFENSIVE |

- **Allocation Check:** Sector Weights + Cash = **100.0%**
- **Regime Cap Profile:** DISINFLATION_RISK_ON
- **Regime Cap Applied:** None
- **Strategic Cash (15):** 41.0%
- **Tactical Reserve (Cap / Unallocated):** 41.4%


**Deleveraging Priority Preview:**
- 기준: Divergence → Momentum → Score → Current Weight
1. Energy (priority_score=0.43, score=-0.29, weight=0.0%, div=ALIGNED, mom=0)
2. Utilities (priority_score=0.08, score=-0.05, weight=2.1%, div=ALIGNED, mom=0)
3. Materials (priority_score=0.0, score=0.0, weight=0.0%, div=ALIGNED, mom=0)
4. Financials (priority_score=-0.1, score=0.21, weight=0.0%, div=ALIGNED, mom=0)
5. Health Care (priority_score=-0.22, score=0.69, weight=9.7%, div=ALIGNED, mom=1)

**Leveraging Priority Preview:**
- 기준: Score → Momentum → Positive Divergence
1. Communication Services (priority_score=4.85, score=0.85, weight=0.0%, div=POSITIVE_DIVERGENCE, mom=2)
2. Industrials (priority_score=2.45, score=0.95, weight=0.0%, div=ALIGNED, mom=1)
3. Consumer Staples (priority_score=2.19, score=0.69, weight=5.8%, div=ALIGNED, mom=1)
4. Health Care (priority_score=2.19, score=0.69, weight=9.7%, div=ALIGNED, mom=1)
5. Financials (priority_score=0.21, score=0.21, weight=0.0%, div=ALIGNED, mom=0)
- **Divergence Adjustment:** Consumer Discretionary penalized in weight sizing

### 🧬 19) Execution Layer (ETF Mapping)

| Sector | ETF | Weight | Action | Divergence | Classification |
| :--- | :---: | :---: | :--- | :--- | :--- |
| Consumer Staples | XLP | 5.8% | SMALL | ALIGNED | ALIGNED |
| Health Care | XLV | 9.7% | SMALL | ALIGNED | ALIGNED |
| Utilities | XLU | 2.1% | MICRO | ALIGNED | ALIGNED |


### 🧬 19.5) Execution / Style Translation Layer
- **Implementation Focus:** Environment-Aware Stock Types

**Execution Notes:**
- Flow building → selective expansion allowed if risk controls remain stable.

**Preferred Company Traits:**
- High-conviction leaders with cross-asset confirmation

**Risk Control / Avoid:**
- Unscreened speculative exposure

---


---

## 🌐 Country ETF Risk Monitor

### BND
- **Crash?** False
- **Risk Level:** NORMAL
- **Z-Score (1d):** -2.7603977864186766
- **Z-Score (5d):** -0.9891236775522549

### EEM
- **Crash?** False
- **Risk Level:** NORMAL
- **Z-Score (1d):** 1.5525198971003769
- **Z-Score (5d):** 1.0218075684789678

### EIS
- **Crash?** False
- **Risk Level:** NORMAL
- **Z-Score (1d):** 1.3401635595918304
- **Z-Score (5d):** 1.1869402376625415

### EMB
- **Crash?** False
- **Risk Level:** NORMAL
- **Z-Score (1d):** -0.1357276443799383
- **Z-Score (5d):** 0.008081785444010215

### EWJ
- **Crash?** False
- **Risk Level:** NORMAL
- **Z-Score (1d):** 2.2027504246120033
- **Z-Score (5d):** 0.9269186420269588

### FXI
- **Crash?** False
- **Risk Level:** NORMAL
- **Z-Score (1d):** 0.7074049121753208
- **Z-Score (5d):** 0.4104172500367503

### GLD
- **Crash?** False
- **Risk Level:** NORMAL
- **Z-Score (1d):** 0.8493975432507946
- **Z-Score (5d):** 0.48686657838175407

### SPY
- **Crash?** False
- **Risk Level:** NORMAL
- **Z-Score (1d):** 2.439936870146456
- **Z-Score (5d):** 1.2070177229090056

### VXX
- **Crash?** False
- **Risk Level:** NORMAL
- **Z-Score (1d):** -1.4381581467731182
- **Z-Score (5d):** -1.1967099205062781
