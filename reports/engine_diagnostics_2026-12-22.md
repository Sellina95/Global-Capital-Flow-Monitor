# ENGINE DIAGNOSTICS
**Date:** 2026-12-22
**Data as of:** 2026-12-21

## ⚡ Strategic War Room (통합 대응)
> **시스템 상태: 🚨 ALERT**
> **판단 요약: 데드맨 스위치 발동 / 자산 보호 모드 강제 전환**

### 🕓 Intraday Historical Trigger Log
- [2026-12-22 16:27:44 KST] ALERT | SEW=DEADMAN | EVENT=NORMAL | credit=CREDIT_WATCH(3.65%) | flow=CONFIRMED_FLOW -> CONFIRMED_FLOW | flow_delta=0 | persistence=13 | flow_alert=CONFIRMED_FLOW | PortfolioAction=NONE | Cross-Asset Shock spike=0, extreme=1 | spike=0 extreme=1 | corr_break=NO | email=YES | z={'SPY': 1.1982906292708229, 'QQQ': 3.5167337208465446, 'VIX': 1.2757727427719685, 'DXY': -0.1269385919482314, 'WTI': -0.40394189905205435}
👉 해석: 오늘 장중 HARD DEADMAN 이벤트가 발생했으며, 현재도 자산 보호 모드가 유지 중입니다.

### 🎯 Exposure Framework
- **Base Exposure (전략 기준): 72%**
- **Final Exposure (실행 기준): 0%**

- **Portfolio Stance:** EXIT / 0%

- **[14번 구조·수급 괴리]:** 🚨 **ALIGNED** -> **해석:** 구조와 가격, 수급이 조화를 이루며 추세 유지 중
### 🟢 Current SEW Status
- **SEW:** DEADMAN | 🚨 SEW HARD DEADMAN — 장중 실시간 이상징후 감지. 평소 시장 범위를 벗어난 움직임이 관측되고 있습니다. 금일 시장 변동성과 포지션 리스크에 주의하십시오. SEW는 총노출을 직접 변경하지 않습니다.
- **Event Type:** NORMAL → 정상 상태 / 구조적 리스크 없음
- **Spike Monitor:** Spike 0 / Extreme 1
- **Current Reason:** Cross-Asset Shock spike=0, extreme=1

- **[15번 데드맨]:** 🚨 ACTIVATED
- **[14번 수급 시그널]:** 🚨 **STAY (포지션 유지)**

### 🔬 Structural Layer (12.5~12.8)
- **Structural Layer:**
  - Growth Sustainability → **FRAGILE_EXPANSION** (Expansion remains possible, but the growth structure is not yet broad or durable. Monitor demand confirmation.)
  - Flow Authenticity → **EARLY_ROTATION** (Participation is emerging, but confirmation remains limited.)
  - Leadership Breadth → **MEGA_CAP_SQUEEZE_RISK** (Leadership is heavily concentrated in mega-cap/AI-related names, increasing squeeze and reversal risk.)
  - Positioning Stress → **STABLE_BUT_CROWDED** (Positioning is becoming crowded, but market structure remains stable.)

## 🎯 Final Decision (War Room Override)
- **Final Action:** **EXIT**
- **Final Exposure:** **0%**
- **Base Context:** phase=RISK-ON / REFLATION / narrative=INCREASE / base_exposure=72%
- **SEW:** DEADMAN / NORMAL
- **Divergence:** ALIGNED / **STAY (포지션 유지)**
- **Drift:** ⚡ STRUCTURAL DRIFT / NEUTRAL / NONE / score=7
- **Flow:** ⚡ BUILDING / score=6
- **Gamma:** 🟡 POSITIVE-TRANSITION
- **Tactical Action:** ADD / MEDIUM (20~40%) / MEDIUM-HIGH
- **Positioning:** pos_z=0.23
- **Warning Score:** 1 (6.5 상관관계 붕괴)
- **Tactical Why:** Flow building confirmed + gamma turning + no shock
- **Why:** SEW DEADMAN 발동 → 즉시 EXIT / 익스포저 0% → 상위 레이어(SEW/Divergence)가 Narrative보다 우선 → Warning Score 1 → 경미한 이상신호, 모니터링 강화 → Tactical=ADD / Flow=⚡ BUILDING(6) / Drift=⚡ STRUCTURAL DRIFT(7) / Gamma=🟡 POSITIVE-TRANSITION → Tactical ADD → 상위 리스크 조건 미충족, 최종판단에는 보수 반영

### 🚩 Market Regime Status
- **국면 전환 감지:** 🚨 **TRANSITION / MIXED (전환·혼조)** → **RISK-ON / REFLATION**
- **Structural Regime:** **REFLATION**

---

## 📊 Daily Macro Signals

- **미국 10년물 금리**: 5.010  (+0.62% vs 4.979)
- **달러 인덱스**: 106.160  (-0.12% vs 106.290)
- **WTI 유가**: 81.940  (+0.85% vs 81.250)
- **변동성 지수 (VIX)**: 17.000 (-2.24% vs 17.390)
- **원/달러 환율**: 1342.400  (+0.27% vs 1338.800)

---

## 🧭 Strategist Commentary (Seyeon’s Filters)

### 🧩 1) Market Regime Filter
- **정의:** 지금 어떤 장(場)인지 판단하는 *시장 국면 필터*
- **추가 이유:** 같은 지표도 ‘국면’에 따라 의미가 완전히 달라지기 때문

- **VIX 레벨:** 17.00 → **Mid (Neutral/Mixed)**
- **핵심 조합(전일 대비 방향):** US10Y(↑) / DXY(↓) / VIX(↓)
- **판정:** **RISK-ON / REFLATION | Flow:  (Flow Weak)**
- **근거:** 금리↓ + 달러↓ + VIX↓ → 위험자산 선호/유동성 기대

### 💧 2) Liquidity Filter (Enhanced)
- **질문:** 시장에 새 돈이 들어오는가, 말라가는가?
- **추가 이유:** US10Y/DXY/VIX는 ‘시장의 기대’를 보여주고, FCI는 ‘현실의 압박’을, Real Rates는 ‘위험을 감수할 유인’을 보여준다.

- **기대(가격) 신호:** US10Y(↑) / DXY(↓) / VIX(↓)
- **현실(FCI):** value=-0.433 / level=EASY (완화) / update=low-frequency | as of: 2026-12-22 (latest available)
- **유인(Real Rates):** value=2.840 / level=RESTRICTIVE (유인↓) / dir(→) | as of: 2026-12-22 (latest available)
- **판정:** **LIQUIDITY MIXED / FRAGILE (혼조·취약)**
- **근거:** 기대(가격)와 현실(FCI)/유인(실질금리) 정렬이 불완전
- **Note:** FCI는 저빈도 금융환경 프록시로 level 중심 해석, Real Rates는 영업일 기준 변화 방향을 함께 반영함

### 🏛️ 3) Policy Filter (with Expectations)
- **질문:** 중앙은행·정책 환경은 완화인가, 긴축인가?

- **가격(현재) 신호:** US10Y(↑) / DXY(↓) / VIX(↓)
- **Policy Bias: MIXED (혼조) (WEAK, score=-0.5) | REAL_RATEΔ +0.000 / FCI value=-0.433 (low-frequency) / DXYΔ -0.130 / US10YΔ +0.031**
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
- **Spread as of:** 2026-12-18 (FRED latest)
- **HY_OAS level:** 3.65% → **WARM (경계)**
- **방향(전일 대비):** HY_OAS(↓) / -1.62%
- **판정:** **CREDIT WATCH**
- **근거:** 스프레드 상승 구간 진입 → 리스크 프리미엄 확대 가능 / 스프레드가 좁혀지는 중 → 공포 온도 완화
- **Note:** HY OAS는 매일 갱신되지 않을 수 있어, ‘최근 available 값’을 반영함

### 🧾 4.5) Credit Stress Filter (HYG vs LQD)
- **질문:** 크레딧 시장이 먼저 ‘리스크오프’를 말하고 있는가?
- **추가 이유:** HYG가 LQD보다 약해지면, 시장이 ‘위험을 감수할 이유가 없다’고 판단하기 시작했을 가능성
- **방향(전일 대비):** HYG(↑) / LQD(↓)
- **HYG:** today 76.160 / prev 76.040 / pct 0.16%
- **LQD:** today 102.970 / prev 103.200 / pct -0.22%
- **판정:** **CREDIT RISK-ON (risk appetite improving)**
- **근거:** 하이일드 강세(HYG↑) + 우량채 약세/보합(LQD→/↓) → 위험선호 회복 가능

### 📌 5) Directional Signals (Legacy Filters)
**추가 이유:** 개별 자산의 단기 방향성과 노이즈 강도를 구분해 과도한 해석을 방지하기 위함
- 미국 금리(US10Y) **(Strong, +0.62%)** → 완화 기대 약화/금리 부담
- DXY **(Mild, -0.12%)** → 달러 약세/리스크 선호
- WTI **(Clear, +0.85%)** → 인플레 재자극 가능성
- VIX **(Clear, -2.24%)** → 심리 개선/리스크온
- 원/달러(USDKRW) **(Clear, +0.27%)** → 원화 약세/수급 부담
- HYG (High Yield ETF) **(Mild, +0.16%)** → 크레딧 위험선호↑
- LQD (IG Bond ETF) **(Mild, -0.22%)** → 우량채 약세(리스크온 성향)

### 🧩 6) Cross-Asset Filter (자산군 연쇄 반응 분석)
- **추가 이유:** 단일 지표의 노이즈를 제거하고, 매크로 충격이 자산군 전반으로 확산되는 **전이 경로(Transmission Path)**를 파악하기 위함

- **금리 상승(US10Y↑)** → 실질 금리 압박 → 달러 강세(DXY↑) 유도: **신흥국 자본 유출 및 고밸류 성장주 할인율 부담 증가**
- **변동성 하락(VIX↓)** → 심리 개선(Risk-On): **자산군 전반의 위험 수용 여력(Risk Appetite) 회복 및 랠리 지속 가능성**
- **유가 상승(WTI↑)** → 기대 인플레이션 자극: **제조/운송업 비용 부담 가중 및 중앙은행의 긴축 유지 명분 강화**

> **[Strategic Note]:** 위 연쇄 반응이 역사적 상관관계에서 벗어날 경우, **6.5) Correlation Break Monitor**를 통해 국면 전환 여부를 정밀 판별함

### 🌊 Drift Monitor (v4)
- **정의:** 누적 흐름 + ATR 기반 강도 감지

- **SPY:** 🟢 UP | Short-term: SHORT UP | 1D=+0.57% / 5D=+4.89% | Strength: MEDIUM
- **WTI:** 🟡 PULLBACK | Short-term: SHORT DOWN | 1D=-0.44% / 5D=+7.23% | Strength: MEDIUM
- **DXY:** 🟢 UP | Short-term: SHORT DOWN | 1D=+0.06% / 5D=+0.48% | Strength: LOW
- **GOLD:** 🔴 DOWN | Short-term: SHORT UP | 1D=-0.52% / 5D=-3.24% | Strength: LOW

- **Drift Score:** 7
- **State:** **⚡ STRUCTURAL DRIFT**
- **Label:** NEUTRAL
- **SEW Combo Signal:** NONE

- **Market Drift Summary:**
  - Equity (SPY): 🟢 UP / SHORT UP
  - Oil (WTI): 🟡 PULLBACK / SHORT DOWN
  - Dollar (DXY): 🟢 UP / SHORT DOWN
  - Gold (GOLD): 🔴 DOWN / SHORT UP

- **Drivers:**
  - SPY positive drift
  - Credit supports risk
  - Sector breadth expanding
  - Broad cyclical leadership
  - Defensives lagging
  - Dollar not restrictive

### ⚠ 6.5) Correlation Break Monitor
Correlation Break Detected:
- US10Y ↑ but SPY ↑

So What?
- 결론: **공식이 깨진 구간** → 총노출 추가 감산보다 **추격 자제 + 퀄리티/리더 중심 배분**

### ⚠ 6.6) Sector Correlation Break Monitor
No significant sector-level correlation break detected.

### 🧩 7) Risk Exposure Filter (숨은 리스크 분석)
- **추가 이유:** 숫자는 괜찮아 보여도 그 뒤에 숨은 리스크를 식별하기 위함

- **VIX 하락(VIX↓)** → 심리 안정: 리스크 수용 여력 개선
- **금리 상승(US10Y↑)** → 할인율 부담/유동성 압박 가능
- **달러 약세(DXY↓)** → 위험자산 선호/신흥국 부담 완화 가능
- **유가 상승(WTI↑)** → 인플레 압력/실질소득 부담 가능

### 🛰️ 7.2) Geopolitical Early Warning Monitor (FX/Commodities Composite)
- **Geo Stress Score (z-composite):** **+0.01**  *(Level: NORMAL)*
- **Coverage:** 100% *(used weight: 1.30 / defined weight: 1.30)*
- **3D Avg Score:** +0.03
- **Geo Momentum:** -0.02 *(Status: FLAT)*

**Historical Pattern Match (Cosine Similarity):**
- **Closest Historical Match:** Red_Sea
- **Cosine Similarity Score:** 0.422
- **Similarity Signal:** Weak Historical Match
- **Top Similarity Matches:**
  - Red_Sea: 0.422
  - Israel_2023: 0.248
  - Iran_Crisis_2020: 0.126
- **Top Drivers:**
  - VIX: z_used=-0.66 (z1d=-0.24, z5d=-1.30, raw_w=0.18, norm_w=0.14) → contrib=-0.09
  - BDRY: z_used=+1.39 (z1d=+1.22, z5d=+1.65, raw_w=0.05, norm_w=0.04) → contrib=+0.05
  - WTI: z_used=+0.68 (z1d=+0.37, z5d=+1.15, raw_w=0.10, norm_w=0.08) → contrib=+0.05
  - EEM: z_used=-0.52 (z1d=+0.53, z5d=+0.51, raw_w=0.10, norm_w=0.08) → contrib=-0.04
- **Missing/Skipped:** None
- **Sovereign Spread factors included:** KR10Y_SPREAD, JP10Y_SPREAD, DE10Y_SPREAD, IL10Y_SPREAD

**Trade Information:**
- 지정학 스트레스 프록시가 평온. 기존 매크로 레짐/리스크 예산 신호를 우선.
- 역사적 위기 패턴 유사도는 낮습니다. 현재는 **Red_Sea** 유형과 가장 가깝지만, 전면적 지정학 쇼크보다는 제한적·국지적 리스크 모니터링 구간으로 해석됩니다.
- **Country ETF Crash?** No (BND, EEM, EIS, EMB, EWJ, FXI, GLD, SPY, VXX)

### ⚡ 7.3) Pseudo Gamma Filter
- **정의:** 옵션 데이터 없이 시장의 감마 환경을 추론
- **주의:** Dealer Gamma Bias 숫자와 Pseudo Gamma State는 서로 다른 레이어

- **Pseudo Gamma State:** 🟡 POSITIVE-TRANSITION
- **Dealer Gamma Bias:** 1.48 (NEUTRAL / transition zone)
- **Bias:** VIX는 안정적이나 Drift가 형성 중
- **Strategy:** 초기 방향성 관찰 / 과도한 추격 금지

- **Drift Score:** 7 (⚡ STRUCTURAL DRIFT)
- **VIX:** 17.0
- **SEW:** DEADMAN / NORMAL

- **🚀 Combo Signal:** ⚠️ SHOCK but gamma not fully negative

### 🏦 Institutional Flow Engine (v2-minimal)
- **정의:** 기관성 자금이 뉴스 전에 남기는 흔적을 구조적으로 탐지

- **Raw Flow State:** **⚡ BUILDING**
- **Transition State:** **TRACE_BUILDING**
- **Flow Delta:** +1 (prev=5 → current=6)
- **Persistence Days:** 13
- **Transition Note:** 기관성 흐름이 전일 대비 강화
- **Confidence:** **MEDIUM-HIGH**
- **Action Bias:** **WATCHLIST**

- **Drift:** ⚡ STRUCTURAL DRIFT / NEUTRAL / NONE
- **Gamma:** 🟡 POSITIVE-TRANSITION / ⚠️ SHOCK but gamma not fully negative
- **SEW:** DEADMAN / NORMAL
- **Positioning (POS_Z):** 0.23
- **Validation Score:** 4 (boost applied: +2)

- **Drivers:**
  - Drift strong
  - Gamma transition
  - Cross-asset risk participation
  - Credit confirms risk appetite
  - Leadership breadth expanding
  - Cyclical leadership over defensives

### 🎯 8) Incentive Filter (Wall St. Logic)

**핵심 신호:** 장단기차(16.00bp) | 실질금리(2.84%) | DXY(106.16)
*(as of: RealRate: 2026-12-22 / FRED last available)*

❌ **자본이 탈출하는 곳 (Short Incentive):**
고금리(실질금리 2% 상회) 부담으로 인한 리스크 오프 신호

- **Note:** 실질금리와 달러는 자본의 '기회비용'을 결정하는 핵심 유인책입니다.

### 🔍 9) Cause Filter
- **질문:** 무엇이 이 움직임을 만들었는가?
- **핵심 신호:** 금리↑ + 달러↓ + 유가↑ + VIX↓
- **최종 판정:** **비용 상승형 물가 부담 및 경기 둔화 우려 반영**

### 🔄 10) Direction Filter
- **질문:** 오늘 움직임은 ‘노이즈’인가 ‘의미 있는 변화’인가?
- **강도:** US10Y(Strong) / DXY(Mild) / WTI(Clear) / VIX(Clear)
- **판정:** **SIGNIFICANT MOVE (의미 있는 변화)**

### ⏳ 11) Timing Filter
- **질문:** 이 신호는 단기/중기/장기 중 어디에 더 중요하게 작용하는가?
- **가이드:**
  - 금리/달러의 ‘레벨’ 변화는 중기(수 주~수개월) 영향이 더 큼
  - VIX 급등/급락은 단기(수 일~수 주) 심리 변화에 민감
- **Today snapshot:** US10Y(5.010), DXY(106.160), VIX(17.00)

### 🏗️ 12) Structural Filter (v3)
- **질문:** 글로벌 화폐 가치와 에너지 패권 등 '판'의 변화가 있는가?
- **핵심 신호:** US10Y(↑) / DXY(↓) / GOLD(↓) / VIX(↓) / WTI(↑)
- **Meaningful Move Check:** DXY=-0.1223043111282711 / GOLD=-1.1419560378257005 / US10Y=0.6226177296460736 / VIX=-2.242664769042996 / WTI=0.8492337740384616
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
- **Input Check:** US10Y=5.010000228881836, RealYield=2.84, T10Y2Y=0.16, WTI=81.94000244140625, DXY=106.16000366210938, LiquidityDir=UP, CreditCalm=True, HY_OAS=3.65, DriftLabel=NEUTRAL, FredAsof=2026-12-21

📌 Shadow Note: This filter is observation-only and does not affect Final Exposure, Phase, or Sector Allocation.




### 12.8) Positioning Stress Filter [SHADOW]

- **Score:** 2
- **Label:** STABLE_BUT_CROWDED
- **Strategic Interpretation:** Positioning is becoming crowded, but market structure remains stable.

**Positioning Notes**
- Term Structure: VIX3M-VIX=2.89 → healthy contango / stable structure
- Short-Term Hedge: VIX9D/VIX=0.87 → calm front-end hedge
- Gamma Structure: Positive gamma extreme → dealer-supported squeeze risk
- Positioning: Neutral positioning

📌 Shadow Note: This filter estimates whether current market behavior reflects structural participation or unstable positioning stress (squeeze / unwind / panic). No impact on Final Exposure or Phase, but used as context for Sector Allocation risk controls.



### 12.6) Flow Authenticity Filter [SHADOW]
- **Score:** 1
- **Label:** EARLY_ROTATION
- **Strategic Interpretation:** Participation is emerging, but confirmation remains limited.
- **Breadth / Participation:** -2
- **Breadth Note:** RSP-SPY return spread=-0.68%p → narrow cap-weight leadership
- **Nasdaq Breadth Note:** QQQE-QQQ return spread=-0.09%p → neutral Nasdaq breadth
- **Positioning / Gamma:** -1
- **Credit Confirmation:** 2
- **Macro Participation:** 2

📌 Shadow Note: This filter estimates whether upside is driven by real accumulation or short-covering. No impact on Final Exposure, Phase, or Allocation.



### 12.7) Leadership Breadth Filter [SHADOW]
- **Score:** -6
- **Label:** MEGA_CAP_SQUEEZE_RISK
- **Strategic Interpretation:** Leadership is heavily concentrated in mega-cap/AI-related names, increasing squeeze and reversal risk.

**Leadership Notes**
- QQQ-SPY spread=-0.55%p → growth leadership weak
- SMH-QQQ spread=-1.01%p → AI/tech rally not semiconductor-broad
- SOXX-QQQ spread=-0.83%p → chip breadth lagging
- IWM-SPY spread=-0.27%p → small-cap participation neutral
- XLF-SPY spread=-0.49%p → sector diffusion weak
- XLI-SPY spread=-0.10%p → sector diffusion neutral
- XLY-SPY spread=-0.67%p → sector diffusion weak

📌 Shadow Note: This filter checks whether leadership is broadening beyond mega-cap tech/AI. No impact on Final Exposure or Phase, but used as context for Sector Allocation risk controls.


### 🧠 13) Narrative Engine (v2 + Risk Budget + Drift)
- **정의:** 구조·심리·크레딧·유동성·국면을 통합해 오늘의 리스크 액션을 결정
- **추가 이유:** 지표는 많지만 전략가는 결국 ‘리스크를 늘릴지/줄일지/유지할지’를 판단해야 하기 때문

- **Structure Bias:** Policy Bias: MIXED (혼조) (WEAK, score=-0.5) | REAL_RATEΔ +0.000 / FCI value=-0.433 (low-frequency) / DXYΔ -0.130 / US10YΔ +0.031 (정상)
- **Sentiment (Fear&Greed):** 48.725053506575335 (NEUTRAL)
- **Credit Calm:** True
- **Liquidity (NET_LIQ):** UP (MID)
- **Structural Regime:** REFLATION
- **Operational Phase:** RISK-ON / REFLATION (Cap: 85)
- **Macro Tilt:** +6
- **Drift:** ⚡ STRUCTURAL DRIFT / NEUTRAL / NONE
- **Drift Score:** 7
- **Flow Score:** 6
- **Flow Continuity:** CONFIRMED_FLOW → ⚡ BUILDING (FLOW_PERSISTENCE, tilt=+1)
- **Flow Regime Tilt:** +3 / Flow-Gamma Tilt: +2

- **🎯 Final Risk Action:** **INCREASE**
- **Risk Budget (0~100):** **80**
- **Narrative:** 구조=MIXED / 심리=NEUTRAL / 유동성=증가/중간 / 크레딧=안정 / 드리프트=⚡ STRUCTURAL DRIFT (NEUTRAL) / 수급=0.23 → Phase=RISK-ON / REFLATION

### ⚠ 14) Divergence Monitor (Macro vs Positioning)
- **추가이유:** 시장 가격과 정책 사이의 괴리 및 수급의 '질'을 파악하여 폭발적 반전 가능성 진단
- **핵심질문:** 정책은 이런데 주가는 왜 반대로 가지?(Anomaly) 그 뒤에 숨은 수급 주체(CTA, Dealer)들은 지금 어떤 상태인가?

- **Structure(3번):** `MIXED` | **Price(Regime):** `RISK-ON` | **Bucket:** `RISK-ON` | **VIX:** `17.00`
- **Positioning Data:** Z-Score: `0.23` (>2.2 시 Run) | Gamma: `1.48` (<0.5 시 Run) | CTA: `-1.0` (추세 변곡점 확인)
- **Status:** **ALIGNED** -> **해석:** 구조와 가격, 수급이 조화를 이루며 추세 유지 중
- **Action Signal:** 🚨 **STAY (포지션 유지)**

### 🎯 15) Volatility-Controlled Exposure (v3.2)
- **정의:** 13번 Risk Budget 실행 브레이크 레이어
- **추가 이유:** 전략 판단(13) 이후 실제 진입 강도를 조절하기 위함

- **Base Risk Budget (13):** 80
- **VIX Level:** 17.00 (NORMAL) | **Change:** -2.24%
- **Positioning Layer:** ⚠️ Bearish CTA(-1.0)
- **Brake Drivers:** ⚠️ Bearish CTA

- **📊 Recommended Exposure:** **72%**

### 🎨 16) Style Tilt (v1.1)
- **정의:** Macro 구조 기반 스타일 기울기 판단
- **추가 이유:** 같은 Risk-On이라도 어떤 유형의 자산이 유리한지 구분

- **Growth vs Value:** **VALUE TILT**
- **Duration Tilt:** **SHORT DURATION FAVORED**
- **Cyclical vs Defensive:** **CYCLICAL FAVORED**

### 🧩 17) Factor Layer (v1)
- **정의:** 시장을 움직이는 핵심 위험 요인 판별
- **추가 이유:** 자금이 무엇에 민감하게 반응하는지 파악

- **Duration Factor:** SHORT DURATION FAVORED
- **Inflation Factor:** NEUTRAL
- **USD Factor:** NEUTRAL
- **Credit Factor:** CREDIT SUPPORTIVE

### 🏭 18) Sector Allocation Engine (v3.3)

**Context:** phase=RISK-ON / REFLATION / T10Y2Y=0.16 (FLAT / FRAGILE) / VIX=17.00 (VOLATILITY NORMAL) / liquidity=UP-MID / credit=True

**Signal Priority:** VOL > LIQ > CURVE > CREDIT > PHASE > FLOW > MOM

**Macro Profile:** DISINFLATION_RISK_ON
**Macro Inputs Debug:** phase=RISK-ON / REFLATION / us10y_pct=+0.62% / dxy_pct=-0.12% / wti_pct=+0.85% / vix=17.00 / liq_easy=True / liq_tight=False / credit_calm=True / flow_score=6

**Flow Overlay:** flow_score=6 / flow_state=⚡ BUILDING / drift_label=NEUTRAL / gamma=🟡 POSITIVE-TRANSITION
**Flow Notes:** NEUTRAL + FLOW ACTIVE → XLK/XLI 소폭 가점 | Gamma POSITIVE → 리더 섹터 가점

**Overweight:** Technology, Consumer Discretionary, Industrials, Communication Services, Health Care, Real Estate

**Underweight:** Financials, Consumer Staples, Utilities, Energy, Materials

**Scoreboard:**
- Technology: +2.2  (+2 LIQ, +1.5 PHASE, +1.5 FLOW, = +2.2)
- Consumer Discretionary: +1.4  (+1.5 LIQ, +1 PHASE, +1 MOM, = +1.4)
- Industrials: +1.2  (+1.5 LIQ, +1 FLOW, +1 MOM, = +1.2)
- Communication Services: +0.8  (+0.5 PHASE, +2 MOM, = +0.8)
- Health Care: +0.6  (+1 CURVE, = +0.6)
- Real Estate: +0.1  (+1 MOM, = +0.1)
- Energy: -0.2  (-1 MOM, = -0.2)
- Materials: -0.2  (-1 MOM, = -0.2)
- Utilities: -0.7  (-1 LIQ, -0.5 PHASE, +1 MOM, = -0.7)
- Consumer Staples: -1.3  (+1 CURVE, -1 MOM, = -1.3)
- Financials: -1.5  (+1 LIQ, -1 MOM, = -1.5)

**Rationale (Why the score exists: 섹터 점수의 핵심 드라이버)**
- OW Technology: FLOW_WEAK → 이론상 우호하나 실제 자금 유입 확인 부족
- OW Technology: +2: 유동성 완화 → 성장주/베타 우호
- OW Technology: +1.5: Disinflation Risk-On → 성장주/장기 듀레이션 우호
- OW Consumer Discretionary: FLOW_WEAK → 이론상 우호하나 실제 자금 유입 확인 부족
- OW Consumer Discretionary: +1.5: 유동성 완화 → 소비 민감주 우호
- OW Consumer Discretionary: +1: Disinflation Risk-On → 소비 베타 우호
- OW Industrials: +1.5: 유동성 완화 → 경기민감 회복
- OW Industrials: +0.5: Flow Overlay → 경기민감 확인용 가점
- OW Communication Services: TACTICAL_MOMENTUM_ONLY → 거시 근거 약하지만 단기 리더십 존재
- OW Communication Services: +0.5: Disinflation Risk-On → 플랫폼/성장 섹터 우호
- OW Communication Services: +2: Relative Strength 강세 (vs SPY) → 자금 유입 확인
- UW Financials: THEORY_TRAP → 거시/이론 우호 대비 실제 자금흐름 및 상대강도 약세
- UW Financials: +1: 유동성 완화 → 위험선호 회복
- UW Financials: -1: Relative Strength 약세 (vs SPY) → 소외 섹터

**Regime Controller:**
- BALANCED (avg_divergence=-0.67, dispersion=1.41)
- Correlation Break: True / Type=NONE
- Break Reasons: US10Y ↑ but SPY ↑
- Interpretation: 디스인플레이션 리스크온 / 성장주·소비 베타 우호

**Divergence / Classification Monitor (Theory vs Flow alignment: 이론과 실제 자금흐름 정렬 여부)**
- Technology: FLOW_WEAK (theory=+3.5, flow=+0.5, final=+2.2)
- Consumer Discretionary: FLOW_WEAK (theory=+2.5, flow=+0.7, final=+1.4)
- Communication Services: TACTICAL_MOMENTUM_ONLY (theory=+0.5, flow=+1.4, final=+0.8)
- Real Estate: TACTICAL_MOMENTUM_ONLY (theory=+0.0, flow=+0.7, final=+0.1)
- Consumer Staples: THEORY_TRAP (theory=+1.0, flow=-0.7, final=-1.3)
- Financials: THEORY_TRAP (theory=+1.0, flow=-0.7, final=-1.5)

### 💰 18.5) Tactical Asset Allocation (Execution Weight)
- **Strategic Exposure (15):** **72.0%** → **Regime Adjusted:** **72.0%**
- **Exposure Override:** BALANCED → Sector Weight Only (No Exposure Change)

| Sector | Score | Divergence | **Weight in Portfolio** | **Action** |
| :--- | :---: | :---: | :---: | :--- |
| Technology | +2.2 | NEGATIVE_DIVERGENCE | **9.8%** | HOLD |
| Consumer Discretionary | +1.4 | NEGATIVE_DIVERGENCE | **2.9%** | HOLD |
| Industrials | +1.2 | ALIGNED | **3.7%** | HOLD |
| Communication Services | +0.8 | POSITIVE_DIVERGENCE | **9.4%** | HOLD |
| Health Care | +0.6 | ALIGNED | **9.5%** | HOLD |
| Real Estate | +0.1 | POSITIVE_DIVERGENCE | **0.8%** | HOLD |
| **Cash & Hedge** | - | - | **51.0%** | DEFENSIVE |

- **Allocation Check:** Sector Weights + Cash = **100.0%**
- **Regime Cap Profile:** DISINFLATION_RISK_ON
- **Participation / Quality Cap Applied:**
  - Industrials: 21.1% → 15.0% (-6.1%)
  - Technology: 13.9% → 0.0% (-13.9%)
  - Consumer Discretionary: 8.7% → 0.0% (-8.7%)
  - Industrials: 15.0% → 0.0% (-15.0%)
  - Communication Services: 16.4% → 0.0% (-16.4%)
  - Real Estate: 1.6% → 0.0% (-1.6%)
- **Strategic Cash (15):** 28.0%
- **Tactical Reserve (Cap / Unallocated):** 23.0%


**Deleveraging Priority Preview:**
- 기준: Divergence → Momentum → Score → Current Weight
1. Consumer Staples (priority_score=10.77, score=-1.26, weight=12.0%, div=NEGATIVE_DIVERGENCE, mom=0)
2. Financials (priority_score=10.19, score=-1.46, weight=0.9%, div=NEGATIVE_DIVERGENCE, mom=0)
3. Technology (priority_score=2.55, score=2.2, weight=9.8%, div=NEGATIVE_DIVERGENCE, mom=0)
4. Consumer Discretionary (priority_score=2.31, score=1.37, weight=2.9%, div=NEGATIVE_DIVERGENCE, mom=1)
5. Health Care (priority_score=0.21, score=0.59, weight=9.5%, div=ALIGNED, mom=0)

**Leveraging Priority Preview:**
- 기준: Score → Momentum → Positive Divergence
1. Communication Services (priority_score=4.81, score=0.81, weight=9.4%, div=POSITIVE_DIVERGENCE, mom=2)
2. Industrials (priority_score=2.70, score=1.2, weight=3.7%, div=ALIGNED, mom=1)
3. Real Estate (priority_score=2.58, score=0.08, weight=0.8%, div=POSITIVE_DIVERGENCE, mom=1)
4. Health Care (priority_score=0.59, score=0.59, weight=9.5%, div=ALIGNED, mom=0)
5. Consumer Discretionary (priority_score=-0.13, score=1.37, weight=2.9%, div=NEGATIVE_DIVERGENCE, mom=1)
- **Divergence Adjustment:** Technology, Consumer Discretionary penalized in weight sizing

### 🧬 19) Execution Layer (ETF Mapping)

| Sector | ETF | Weight | Action | Divergence | Classification |
| :--- | :---: | :---: | :--- | :--- | :--- |
| Communication Services | XLC | 9.4% | TACTICAL_ONLY | POSITIVE_DIVERGENCE | TACTICAL_MOMENTUM_ONLY |
| Consumer Discretionary | XLY | 2.9% | WATCHLIST_SMALL | NEGATIVE_DIVERGENCE | FLOW_WEAK |
| Consumer Staples | XLP | 12.0% | AVOID_TRAP | NEGATIVE_DIVERGENCE | THEORY_TRAP |
| Financials | XLF | 0.9% | AVOID_TRAP | NEGATIVE_DIVERGENCE | THEORY_TRAP |
| Health Care | XLV | 9.5% | SMALL | ALIGNED | ALIGNED |
| Industrials | XLI | 3.7% | SMALL | ALIGNED | ALIGNED |
| Real Estate | XLRE | 0.8% | TACTICAL_ONLY | POSITIVE_DIVERGENCE | TACTICAL_MOMENTUM_ONLY |
| Technology | XLK | 9.8% | WATCHLIST_SMALL | NEGATIVE_DIVERGENCE | FLOW_WEAK |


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
- **Z-Score (1d):** -0.7777857368699906
- **Z-Score (5d):** -1.636669609572472

### EEM
- **Crash?** False
- **Risk Level:** NORMAL
- **Z-Score (1d):** 0.5243535684923207
- **Z-Score (5d):** 1.2697620135775025

### EIS
- **Crash?** False
- **Risk Level:** NORMAL
- **Z-Score (1d):** -0.4950098086178542
- **Z-Score (5d):** 0.42893363384652583

### EMB
- **Crash?** False
- **Risk Level:** NORMAL
- **Z-Score (1d):** -0.053257263265689435
- **Z-Score (5d):** 0.21677446766084016

### EWJ
- **Crash?** False
- **Risk Level:** NORMAL
- **Z-Score (1d):** 0.6529110294486565
- **Z-Score (5d):** 1.5521406279683432

### FXI
- **Crash?** False
- **Risk Level:** NORMAL
- **Z-Score (1d):** 0.9078071012322906
- **Z-Score (5d):** 0.7404743805216857

### GLD
- **Crash?** False
- **Risk Level:** NORMAL
- **Z-Score (1d):** -0.3126455386856331
- **Z-Score (5d):** 0.024834728316960052

### SPY
- **Crash?** False
- **Risk Level:** NORMAL
- **Z-Score (1d):** 0.4509507928091857
- **Z-Score (5d):** 2.2532407254951337

### VXX
- **Crash?** False
- **Risk Level:** NORMAL
- **Z-Score (1d):** -0.3556430354665682
- **Z-Score (5d):** -1.5821331518313337
