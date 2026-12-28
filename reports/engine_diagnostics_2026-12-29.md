# ENGINE DIAGNOSTICS
**Date:** 2026-12-29
**Data as of:** 2026-12-28

## ⚡ Strategic War Room (통합 대응)
> **시스템 상태: 🚨 ALERT**
> **판단 요약: 데드맨 스위치 발동 / 자산 보호 모드 강제 전환**

### 🕓 Intraday Historical Trigger Log
- [2026-12-29 08:25:36 KST] ALERT | SEW=DEADMAN | EVENT=NORMAL | credit=CREDIT_WATCH(3.53%) | flow=CONFIRMED_FLOW -> CONFIRMED_FLOW | flow_delta=0 | persistence=16 | flow_alert=CONFIRMED_FLOW | PortfolioAction=NONE | Cross-Asset Shock spike=2, extreme=0 | spike=2 extreme=0 | corr_break=NO | email=NO | z={'SPY': 2.614570984138933, 'QQQ': 2.670960869389853, 'VIX': -1.381546925347662, 'DXY': -0.41492035392564874, 'WTI': -0.29954662434204393}
👉 해석: 오늘 장중 HARD DEADMAN 이벤트가 발생했으며, 현재도 자산 보호 모드가 유지 중입니다.

### 🎯 Exposure Framework
- **Base Exposure (전략 기준): 34%**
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
  - Growth Sustainability → **LATE_CYCLE_STRAIN** (Growth momentum is weakening and the cycle is showing strain. Financing, demand, or policy support is not strong enough.)
  - Flow Authenticity → **REAL_ACCUMULATION** (Institutional participation appears broad and persistent.)
  - Leadership Breadth → **SELECTIVE_EXPANSION** (Leadership is improving selectively, but broad market confirmation remains incomplete.)
  - Positioning Stress → **STABLE_BUT_CROWDED** (Positioning is becoming crowded, but market structure remains stable.)

## 🎯 Final Decision (War Room Override)
- **Final Action:** **EXIT**
- **Final Exposure:** **0%**
- **Base Context:** phase=SOFT RISK-OFF / narrative=STRONG REDUCE / base_exposure=34%
- **SEW:** DEADMAN / NORMAL
- **Divergence:** ALIGNED / **STAY (포지션 유지)**
- **Drift:** WEAK DRIFT (노이즈 가능) / NEUTRAL / NONE / score=1
- **Flow:** 🌱 LIGHT TRACE / score=1
- **Gamma:** 🟢 POSITIVE GAMMA
- **Tactical Action:** REDUCE / DEFENSIVE / MEDIUM
- **Positioning:** pos_z=0.43
- **Warning Score:** 0 (No warning)
- **Tactical Why:** Risk-off environment
- **Why:** SEW DEADMAN 발동 → 즉시 EXIT / 익스포저 0% → 상위 레이어(SEW/Divergence)가 Narrative보다 우선 → Tactical=REDUCE / Flow=🌱 LIGHT TRACE(1) / Drift=WEAK DRIFT (노이즈 가능)(1) / Gamma=🟢 POSITIVE GAMMA → Tactical REDUCE → 방어 기조 유지 / 총노출 추가 감산 없이 배분 보수화

### 🚩 Market Regime Status
- **국면 전환 감지:** 🚨 **RISK-ON (부분 정렬)** → **SOFT RISK-OFF**
- **Structural Regime:** **TIGHTENING_GROWTH_SCARE**

---

## 📊 Daily Macro Signals

- **미국 10년물 금리**: 5.036  (+0.16% vs 5.028)
- **달러 인덱스**: 106.422  (+0.34% vs 106.060)
- **WTI 유가**: 80.160  (-0.95% vs 80.930)
- **변동성 지수 (VIX)**: 15.430 (+4.12% vs 14.820)
- **원/달러 환율**: 1337.940  (+0.13% vs 1336.250)

---

## 🧭 Strategist Commentary (Seyeon’s Filters)

### 🧩 1) Market Regime Filter
- **정의:** 지금 어떤 장(場)인지 판단하는 *시장 국면 필터*
- **추가 이유:** 같은 지표도 ‘국면’에 따라 의미가 완전히 달라지기 때문

- **VIX 레벨:** 15.43 → **Mid (Neutral/Mixed)**
- **핵심 조합(전일 대비 방향):** US10Y(↑) / DXY(↑) / VIX(↑)
- **판정:** **SOFT RISK-OFF | Flow:  (Flow Weak)**
- **근거:** Macro Narrative=TIGHTENING_GROWTH_SCARE / Policy=MIXED / Credit=WATCH

### 💧 2) Liquidity Filter (Enhanced)
- **질문:** 시장에 새 돈이 들어오는가, 말라가는가?
- **추가 이유:** US10Y/DXY/VIX는 ‘시장의 기대’를 보여주고, FCI는 ‘현실의 압박’을, Real Rates는 ‘위험을 감수할 유인’을 보여준다.

- **기대(가격) 신호:** US10Y(↑) / DXY(↑) / VIX(↑)
- **현실(FCI):** value=-0.438 / level=EASY (완화) / update=low-frequency | as of: 2026-12-28 (latest available)
- **유인(Real Rates):** value=2.870 / level=RESTRICTIVE (유인↓) / dir(→) | as of: 2026-12-28 (latest available)
- **판정:** **LIQUIDITY TIGHTENING (유동성 축소)**
- **근거:** 금리↑+달러↑ + (FCI 압박 또는 실질금리 유인↓) → 리스크자산에 불리
- **Note:** FCI는 저빈도 금융환경 프록시로 level 중심 해석, Real Rates는 영업일 기준 변화 방향을 함께 반영함

### 🏛️ 3) Policy Filter (with Expectations)
- **질문:** 중앙은행·정책 환경은 완화인가, 긴축인가?

- **가격(현재) 신호:** US10Y(↑) / DXY(↑) / VIX(↑)
- **Policy Bias: TIGHTENING (긴축) (MODERATE, score=+1.5) | REAL_RATEΔ +0.000 / FCI value=-0.438 (low-frequency) / DXYΔ +0.362 / US10YΔ +0.008**
- **Expectations: dict received.**

- **판정:** **POLICY TIGHTENING (긴축)**
- **근거:** 금리↑ + 달러↑ → 긴축 압력
- **한줄요약 ~~** 구조=TIGHTENING (긴축)(MODERATE)는 참고, 가격=POLICY TIGHTENING (긴축) 중심 → 최종 POLICY TIGHTENING (긴축)

### 🧰 4) Fed Plumbing Filter (TGA/RRP/Net Liquidity)
- **질문:** 시장의 ‘달러 체력’은 늘고 있나, 줄고 있나?
- **추가 이유:** 금리·달러가 안정적이어도 유동성이 빠지면 리스크 자산은 쉽게 흔들릴 수 있음
- **Liquidity as of:** 2026-12-23 (FRED latest)
- **NET_LIQ level:** 5856274.0
- **TGA level:** 900374.0
- **RRP level:** 1.415
- **방향(전일 대비):** TGA(↑) / RRP(↓) / NET_LIQ(↓)
- **판정:** **LIQUIDITY DRAINING (유동성 흡수)**
- **근거:** Net Liquidity↓ → 시장 내 달러 여력 축소 가능
- **Note:** TGA/RRP/WALCL은 매일 갱신되지 않을 수 있어, 리포트에는 ‘최근 available 값’을 반영함

### 🌡️ 4.2) High Yield Spread Filter (HY OAS)
- **질문:** 시장 공포의 ‘온도’는 올라가고 있나, 내려가고 있나?
- **추가 이유:** HYG/LQD가 ‘방향’이라면, HY Spread는 ‘강도(얼마나 무서워하는지)’를 보여줌
- **Spread as of:** 2026-12-24 (FRED latest)
- **HY_OAS level:** 3.53% → **WARM (경계)**
- **방향(전일 대비):** HY_OAS(↓) / -0.56%
- **판정:** **CREDIT WATCH**
- **근거:** 스프레드 상승 구간 진입 → 리스크 프리미엄 확대 가능 / 스프레드가 좁혀지는 중 → 공포 온도 완화
- **Note:** HY OAS는 매일 갱신되지 않을 수 있어, ‘최근 available 값’을 반영함

### 🧾 4.5) Credit Stress Filter (HYG vs LQD)
- **질문:** 크레딧 시장이 먼저 ‘리스크오프’를 말하고 있는가?
- **추가 이유:** HYG가 LQD보다 약해지면, 시장이 ‘위험을 감수할 이유가 없다’고 판단하기 시작했을 가능성
- **방향(전일 대비):** HYG(↓) / LQD(↓)
- **HYG:** today 76.290 / prev 76.370 / pct -0.10%
- **LQD:** today 102.920 / prev 103.040 / pct -0.12%
- **판정:** **CREDIT NEUTRAL**
- **근거:** HYG/LQD 방향성이 뚜렷하지 않음

### 📌 5) Directional Signals (Legacy Filters)
**추가 이유:** 개별 자산의 단기 방향성과 노이즈 강도를 구분해 과도한 해석을 방지하기 위함
- 미국 금리(US10Y) **(Strong, +0.16%)** → 완화 기대 약화/금리 부담
- DXY **(Clear, +0.34%)** → 달러 강세/신흥국 부담
- WTI **(Clear, -0.95%)** → 물가 부담 완화
- VIX **(Strong, +4.12%)** → 심리 악화/리스크오프
- 원/달러(USDKRW) **(Mild, +0.13%)** → 원화 약세/수급 부담
- HYG (High Yield ETF) **(Mild, -0.10%)** → 크레딧 스트레스↑
- LQD (IG Bond ETF) **(Mild, -0.12%)** → 우량채 약세(리스크온 성향)

### 🧩 6) Cross-Asset Filter (자산군 연쇄 반응 분석)
- **추가 이유:** 단일 지표의 노이즈를 제거하고, 매크로 충격이 자산군 전반으로 확산되는 **전이 경로(Transmission Path)**를 파악하기 위함

- **금리 상승(US10Y↑)** → 실질 금리 압박 → 달러 강세(DXY↑) 유도: **신흥국 자본 유출 및 고밸류 성장주 할인율 부담 증가**
- **변동성 상승(VIX↑)** → 위험회피(Risk-Off) 강화: **안전 자산(Cash/USD) 선호도 급증 및 하이일드 스프레드 확대 압력**
- **유가 하락(WTI↓)** → 물가 부담 완화: **실질 구매력 회복 및 긴축 압력 완화(Dovish Tilt) 가능성 시사**

> **[Strategic Note]:** 위 연쇄 반응이 역사적 상관관계에서 벗어날 경우, **6.5) Correlation Break Monitor**를 통해 국면 전환 여부를 정밀 판별함

### 🌊 Drift Monitor (v4)
- **정의:** 누적 흐름 + ATR 기반 강도 감지

- **SPY:** 🟡 PULLBACK | Short-term: SHORT UP | 1D=-0.21% / 5D=+1.55% | Strength: LOW
- **WTI:** 🔴 DOWN | Short-term: MIXED | 1D=-0.99% / 5D=-1.38% | Strength: LOW
- **DXY:** 🟢 UP | Short-term: SHORT UP | 1D=+0.34% / 5D=+0.12% | Strength: LOW
- **GOLD:** 🔴 DOWN | Short-term: SHORT UP | 1D=-1.02% / 5D=-1.86% | Strength: LOW

- **Drift Score:** 1
- **State:** **WEAK DRIFT (노이즈 가능)**
- **Label:** NEUTRAL
- **SEW Combo Signal:** NONE

- **Market Drift Summary:**
  - Equity (SPY): 🟡 PULLBACK / SHORT UP
  - Oil (WTI): 🔴 DOWN / MIXED
  - Dollar (DXY): 🟢 UP / SHORT UP
  - Gold (GOLD): 🔴 DOWN / SHORT UP

- **Drivers:**
  - Credit supports risk

### ⚠ 6.5) Correlation Break Monitor
No significant correlation break detected.

### ⚠ 6.6) Sector Correlation Break Monitor
No significant sector-level correlation break detected.

### 🧩 7) Risk Exposure Filter (숨은 리스크 분석)
- **추가 이유:** 숫자는 괜찮아 보여도 그 뒤에 숨은 리스크를 식별하기 위함

- **VIX 상승(VIX↑)** → 변동성 확대: 포지션 축소/헤지 수요 증가 가능
- **금리 상승(US10Y↑)** → 할인율 부담/유동성 압박 가능
- **달러 강세(DXY↑)** → 신흥국·원자재·원화 등 위험자산에 부담
- **유가 하락(WTI↓)** → 물가 부담 완화 가능

### 🛰️ 7.2) Geopolitical Early Warning Monitor (FX/Commodities Composite)
- **Geo Stress Score (z-composite):** **-0.68**  *(Level: NORMAL)*
- **Coverage:** 81% *(used weight: 1.05 / defined weight: 1.30)*
- **3D Avg Score:** -0.32
- **Geo Momentum:** -0.36 *(Status: FALLING)*

**Historical Pattern Match (Cosine Similarity):**
- **Closest Historical Match:** Israel_2023
- **Cosine Similarity Score:** -0.239
- **Similarity Signal:** Weak Historical Match
- **Top Similarity Matches:**
  - Israel_2023: -0.239
  - Iran_Crisis_2020: -0.331
  - Ukraine_2022: -0.370
- **Top Drivers:**
  - USDCNH: z_used=-2.75 (z1d=-3.26, z5d=-1.98, raw_w=0.18, norm_w=0.17) → contrib=-0.47
  - GOLD: z_used=-0.57 (z1d=-0.50, z5d=-0.67, raw_w=0.12, norm_w=0.11) → contrib=-0.07
  - VIX: z_used=-0.30 (z1d=+0.24, z5d=-1.12, raw_w=0.18, norm_w=0.17) → contrib=-0.05
  - USDJPY: z_used=-1.01 (z1d=+1.56, z5d=+0.18, raw_w=0.05, norm_w=0.05) → contrib=-0.05
- **Missing/Skipped:** KR10Y_SPREAD, JP10Y_SPREAD, DE10Y_SPREAD, IL10Y_SPREAD
- **Sovereign Spread factors included:** None
- **Excluded as stale (over 10 days old):** KR10Y_SPREAD (last yield 2026-11-01), JP10Y_SPREAD (last yield 2026-11-01), DE10Y_SPREAD (last yield 2026-11-01), IL10Y_SPREAD (last yield 2026-11-01)

**Trade Information:**
- 지정학 스트레스는 여전히 정상 범위에 있지만 최근 압력이 완화되고 있는 중입니다. 경계 유지.
- 역사적 위기 패턴 유사도는 낮습니다. 현재는 **Israel_2023** 유형과 가장 가깝지만, 전면적 지정학 쇼크보다는 제한적·국지적 리스크 모니터링 구간으로 해석됩니다.
- **Country ETF Crash?** No (BND, EEM, EIS, EMB, EWJ, FXI, GLD, SPY, VXX)

### ⚡ 7.3) Pseudo Gamma Filter
- **정의:** 옵션 데이터 없이 시장의 감마 환경을 추론
- **주의:** Dealer Gamma Bias 숫자와 Pseudo Gamma State는 서로 다른 레이어

- **Pseudo Gamma State:** 🟢 POSITIVE GAMMA
- **Dealer Gamma Bias:** 1.60 (STABILIZING / dealer gamma proxy supportive)
- **Bias:** Mean-reverting / 딜러가 변동성 흡수
- **Strategy:** 눌림 매수 / 추격 금지

- **Drift Score:** 1 (WEAK DRIFT (노이즈 가능))
- **VIX:** 15.430000305175781
- **SEW:** DEADMAN / NORMAL

- **🚀 Combo Signal:** ⚠️ SHOCK but gamma not fully negative

### 🏦 Institutional Flow Engine (v2-minimal)
- **정의:** 기관성 자금이 뉴스 전에 남기는 흔적을 구조적으로 탐지

- **Raw Flow State:** **🌱 LIGHT TRACE**
- **Transition State:** **FLOW_FADE**
- **Flow Delta:** -5 (prev=6 → current=1)
- **Persistence Days:** 0
- **Transition Note:** 기관성 흐름은 남아 있으나 강도 약화
- **Confidence:** **LOW-MEDIUM**
- **Action Bias:** **OBSERVE**

- **Drift:** WEAK DRIFT (노이즈 가능) / NEUTRAL / NONE
- **Gamma:** 🟢 POSITIVE GAMMA / ⚠️ SHOCK but gamma not fully negative
- **SEW:** DEADMAN / NORMAL
- **Positioning (POS_Z):** 0.43
- **Validation Score:** 1 (boost applied: +1)

- **Drivers:**
  - Credit confirms risk appetite

### 🎯 8) Incentive Filter (Wall St. Logic)

**핵심 신호:** 장단기차(19.00bp) | 실질금리(2.87%) | DXY(106.42)
*(as of: RealRate: 2026-12-28 / FRED last available)*

❌ **자본이 탈출하는 곳 (Short Incentive):**
고금리(실질금리 2% 상회) 부담으로 인한 리스크 오프 신호

- **Note:** 실질금리와 달러는 자본의 '기회비용'을 결정하는 핵심 유인책입니다.

### 🔍 9) Cause Filter
- **질문:** 무엇이 이 움직임을 만들었는가?
- **핵심 신호:** 금리↑ + 달러↑ + 유가↓ + VIX↑
- **최종 판정:** **긴축 공포 및 달러 수급 경색에 따른 '위험회피(Risk-Off)'**

### 🔄 10) Direction Filter
- **질문:** 오늘 움직임은 ‘노이즈’인가 ‘의미 있는 변화’인가?
- **강도:** US10Y(Strong) / DXY(Clear) / WTI(Clear) / VIX(Strong)
- **판정:** **SIGNIFICANT MOVE (의미 있는 변화)**

### ⏳ 11) Timing Filter
- **질문:** 이 신호는 단기/중기/장기 중 어디에 더 중요하게 작용하는가?
- **가이드:**
  - 금리/달러의 ‘레벨’ 변화는 중기(수 주~수개월) 영향이 더 큼
  - VIX 급등/급락은 단기(수 일~수 주) 심리 변화에 민감
- **Today snapshot:** US10Y(5.036), DXY(106.422), VIX(15.43)

### 🏗️ 12) Structural Filter (v3)
- **질문:** 글로벌 화폐 가치와 에너지 패권 등 '판'의 변화가 있는가?
- **핵심 신호:** US10Y(↑) / DXY(↑) / GOLD(↓) / VIX(↑) / WTI(↓)
- **Meaningful Move Check:** DXY=0.3413157835674664 / GOLD=-1.0475210925867198 / US10Y=0.1591164286906514 / VIX=4.116063582407501 / WTI=-0.9514353640959544
- **판정:** **NEUTRAL**
- **근거:** 글로벌 매크로 구조의 특이 신호가 감지되지 않음



### 12.5) Growth Sustainability Filter [SHADOW]
- **Score:** 0
- **Label:** LATE_CYCLE_STRAIN
- **Demand Proxy:** -1
- **Financing:** 0
- **Energy Burden:** 2
- **Policy Capacity:** -1
- **Strategic Interpretation:** Growth momentum is weakening and the cycle is showing strain. Financing, demand, or policy support is not strong enough.
- **Input Check:** US10Y=5.0360002517700195, RealYield=2.87, T10Y2Y=0.19, WTI=80.16000366210938, DXY=106.4219970703125, LiquidityDir=DOWN, CreditCalm=True, HY_OAS=3.53, DriftLabel=NEUTRAL, FredAsof=2026-12-28

📌 Shadow Note: This filter is observation-only and does not affect Final Exposure, Phase, or Sector Allocation.




### 12.8) Positioning Stress Filter [SHADOW]

- **Score:** 1
- **Label:** STABLE_BUT_CROWDED
- **Strategic Interpretation:** Positioning is becoming crowded, but market structure remains stable.

**Positioning Notes**
- Term Structure: VIX3M-VIX=2.82 → healthy contango / stable structure
- Short-Term Hedge: VIX9D/VIX=0.87 → calm front-end hedge
- Gamma Structure: Positive gamma extreme → dealer-supported squeeze risk
- Positioning: Neutral positioning

📌 Shadow Note: This filter estimates whether current market behavior reflects structural participation or unstable positioning stress (squeeze / unwind / panic). No impact on Final Exposure or Phase, but used as context for Sector Allocation risk controls.



### 12.6) Flow Authenticity Filter [SHADOW]
- **Score:** 4
- **Label:** REAL_ACCUMULATION
- **Strategic Interpretation:** Institutional participation appears broad and persistent.
- **Breadth / Participation:** 0
- **Breadth Note:** RSP-SPY return spread=0.16%p → neutral breadth
- **Nasdaq Breadth Note:** QQQE-QQQ return spread=0.12%p → neutral Nasdaq breadth
- **Positioning / Gamma:** 0
- **Credit Confirmation:** 2
- **Macro Participation:** 2

📌 Shadow Note: This filter estimates whether upside is driven by real accumulation or short-covering. No impact on Final Exposure, Phase, or Allocation.



### 12.7) Leadership Breadth Filter [SHADOW]
- **Score:** 3
- **Label:** SELECTIVE_EXPANSION
- **Strategic Interpretation:** Leadership is improving selectively, but broad market confirmation remains incomplete.

**Leadership Notes**
- QQQ-SPY spread=-0.10%p → neutral growth leadership
- SMH-QQQ spread=1.04%p → semiconductor participation strong
- SOXX-QQQ spread=0.92%p → SOX proxy confirms chip breadth
- IWM-SPY spread=-0.10%p → small-cap participation neutral
- XLF-SPY spread=0.01%p → sector diffusion neutral
- XLI-SPY spread=0.22%p → sector diffusion neutral
- XLY-SPY spread=-0.20%p → sector diffusion neutral

📌 Shadow Note: This filter checks whether leadership is broadening beyond mega-cap tech/AI. No impact on Final Exposure or Phase, but used as context for Sector Allocation risk controls.


### 🧠 13) Narrative Engine (v2 + Risk Budget + Drift)
- **정의:** 구조·심리·크레딧·유동성·국면을 통합해 오늘의 리스크 액션을 결정
- **추가 이유:** 지표는 많지만 전략가는 결국 ‘리스크를 늘릴지/줄일지/유지할지’를 판단해야 하기 때문

- **Structure Bias:** Policy Bias: TIGHTENING (긴축) (MODERATE, score=+1.5) | REAL_RATEΔ +0.000 / FCI value=-0.438 (low-frequency) / DXYΔ +0.362 / US10YΔ +0.008 (정상)
- **Sentiment (Fear&Greed):** 53.99029339749846 (NEUTRAL)
- **Credit Calm:** True
- **Liquidity (NET_LIQ):** DOWN (MID)
- **Structural Regime:** TIGHTENING_GROWTH_SCARE
- **Operational Phase:** SOFT RISK-OFF (Cap: 45)
- **Macro Tilt:** -8
- **Drift:** WEAK DRIFT (노이즈 가능) / NEUTRAL / NONE
- **Drift Score:** 1
- **Flow Score:** 1
- **Flow Continuity:** CONFIRMED_FLOW → 🌱 LIGHT TRACE (N/A, tilt=+0)
- **Flow Regime Tilt:** +1 / Flow-Gamma Tilt: +0

- **🎯 Final Risk Action:** **STRONG REDUCE**
- **Risk Budget (0~100):** **33**
- **Narrative:** 구조=TIGHTENING / 심리=NEUTRAL / 유동성=감소/중간 / 크레딧=안정 / 드리프트=WEAK DRIFT (노이즈 가능) (NEUTRAL) / 수급=0.43 → Phase=SOFT RISK-OFF

### ⚠ 14) Divergence Monitor (Macro vs Positioning)
- **추가이유:** 시장 가격과 정책 사이의 괴리 및 수급의 '질'을 파악하여 폭발적 반전 가능성 진단
- **핵심질문:** 정책은 이런데 주가는 왜 반대로 가지?(Anomaly) 그 뒤에 숨은 수급 주체(CTA, Dealer)들은 지금 어떤 상태인가?

- **Structure(3번):** `TIGHTENING` | **Price(Regime):** `SOFT RISK-OFF` | **Bucket:** `RISK-OFF` | **VIX:** `15.43`
- **Positioning Data:** Z-Score: `0.43` (>1.8 시 Run) | Gamma: `1.60` (<0.5 시 Run) | CTA: `1.0` (추세 변곡점 확인)
- **Status:** **ALIGNED** -> **해석:** 구조와 가격, 수급이 조화를 이루며 추세 유지 중
- **Action Signal:** 🚨 **STAY (포지션 유지)**

### 🎯 15) Volatility-Controlled Exposure (v3.2)
- **정의:** 13번 Risk Budget 실행 브레이크 레이어
- **추가 이유:** 전략 판단(13) 이후 실제 진입 강도를 조절하기 위함

- **Base Risk Budget (13):** 33
- **VIX Level:** 15.43 (NORMAL) | **Change:** +4.12%
- **Positioning Layer:** ⚠️ Positive Gamma(1.60)
- **Brake Drivers:** None

- **📊 Recommended Exposure:** **34%**

### 🎨 16) Style Tilt (v1.1)
- **정의:** Macro 구조 기반 스타일 기울기 판단
- **추가 이유:** 같은 Risk-On이라도 어떤 유형의 자산이 유리한지 구분

- **Growth vs Value:** **VALUE TILT**
- **Duration Tilt:** **SHORT DURATION FAVORED**
- **Cyclical vs Defensive:** **DEFENSIVE FAVORED**

### 🧩 17) Factor Layer (v1)
- **정의:** 시장을 움직이는 핵심 위험 요인 판별
- **추가 이유:** 자금이 무엇에 민감하게 반응하는지 파악

- **Duration Factor:** SHORT DURATION FAVORED
- **Inflation Factor:** NEUTRAL
- **USD Factor:** USD TIGHTENING
- **Credit Factor:** CREDIT SUPPORTIVE

### 🏭 18) Sector Allocation Engine (v3.3)

**Context:** phase=SOFT RISK-OFF / T10Y2Y=0.19 (FLAT / FRAGILE) / VIX=15.43 (VOLATILITY NORMAL) / liquidity=DOWN-MID / credit=True

**Signal Priority:** VOL > LIQ > CURVE > CREDIT > PHASE > FLOW > MOM

**Macro Profile:** SOFT_RISK_OFF_DISINFLATION
**Macro Inputs Debug:** phase=SOFT RISK-OFF / us10y_pct=+0.16% / dxy_pct=+0.34% / wti_pct=-0.95% / vix=15.43 / liq_easy=False / liq_tight=True / credit_calm=True / flow_score=1

**Flow Overlay:** flow_score=1 / flow_state=🌱 LIGHT TRACE / drift_label=NEUTRAL / gamma=🟢 POSITIVE GAMMA

**Overweight:** Health Care, Consumer Staples, Utilities, Communication Services, Energy, Industrials

**Underweight:** Technology, Consumer Discretionary, Materials, Real Estate

**Scoreboard:**
- Health Care: +2.2  (+2 LIQ, +1 CURVE, +1.2 PHASE, +1 MOM, = +2.2)
- Consumer Staples: +2.0  (+2 LIQ, +1 CURVE, +0.8 PHASE, +1 MOM, = +2.0)
- Utilities: +0.8  (+1 LIQ, +1 MOM, = +0.8)
- Communication Services: +0.8  (+2 MOM, = +0.8)
- Energy: +0.4  (+1 MOM, = +0.4)
- Industrials: +0.2  (-0.5 PHASE, +1 MOM, = +0.2)
- Real Estate: -0.1  (-1.5 LIQ, +2 MOM, = -0.1)
- Materials: -0.3  (-1 MOM, = -0.3)
- Consumer Discretionary: -0.4  (-1 LIQ, -0.5 PHASE, +1 MOM, = -0.4)
- Technology: -1.4  (-2 LIQ, +0.5 PHASE, -1 MOM, = -1.4)

**Rationale (Why the score exists: 섹터 점수의 핵심 드라이버)**
- OW Health Care: FLOW_WEAK → 이론상 우호하나 실제 자금 유입 확인 부족
- OW Health Care: +2: 유동성 긴축 → 안정적 현금흐름 선호
- OW Health Care: +1: 플랫 커브(0.19) → 방어/퀄리티 선호
- OW Consumer Staples: FLOW_WEAK → 이론상 우호하나 실제 자금 유입 확인 부족
- OW Consumer Staples: +2: 유동성 긴축 → 방어적 필수소비 선호
- OW Consumer Staples: +1: 플랫 커브(0.19) → 경기 민감도 낮은 섹터 선호
- OW Utilities: +1: 유동성 긴축 → 방어주 버퍼
- OW Utilities: +1: Relative Strength 강세 (vs SPY) → 자금 유입 확인
- OW Communication Services: TACTICAL_MOMENTUM_ONLY → 거시 근거 약하지만 단기 리더십 존재
- OW Communication Services: +2: Relative Strength 강세 (vs SPY) → 자금 유입 확인
- UW Technology: +0.5: Soft Risk-Off Disinflation → 금리 안정으로 리더 섹터 일부 유지
- UW Technology: -2: 유동성 긴축 → 고밸류에이션 부담

**Regime Controller:**
- DISLOCATION (avg_divergence=+0.15, dispersion=1.91)
- Correlation Break: False / Type=NONE
- Interpretation: 섹터별 괴리가 큰 불안정 장세 → 포지션 축소와 리더 섹터 검증 필요

**Divergence / Classification Monitor (Theory vs Flow alignment: 이론과 실제 자금흐름 정렬 여부)**
- Health Care: FLOW_WEAK (theory=+4.2, flow=+0.7, final=+2.2)
- Consumer Staples: FLOW_WEAK (theory=+3.8, flow=+0.7, final=+2.0)
- Communication Services: TACTICAL_MOMENTUM_ONLY (theory=+0.0, flow=+1.4, final=+0.8)
- Energy: TACTICAL_MOMENTUM_ONLY (theory=+0.0, flow=+0.7, final=+0.4)
- Industrials: TACTICAL_MOMENTUM_ONLY (theory=-0.5, flow=+0.7, final=+0.2)
- Financials: NEUTRAL (theory=+0.0, flow=+0.0, final=+0.0)
- Technology: AVOID (theory=-1.5, flow=-0.7, final=-1.4)

### 💰 18.5) Tactical Asset Allocation (Execution Weight)
- **Strategic Exposure (15):** **34.0%** → **Regime Adjusted:** **34.0%**
- **Exposure Override:** DISLOCATION → Sector Weight Only (No Exposure Change)

| Sector | Score | Divergence | **Weight in Portfolio** | **Action** |
| :--- | :---: | :---: | :---: | :--- |
| Health Care | +2.2 | NEGATIVE_DIVERGENCE | **6.5%** | DELEVERAGE |
| Consumer Staples | +2.0 | NEGATIVE_DIVERGENCE | **5.8%** | DELEVERAGE |
| Utilities | +0.8 | ALIGNED | **6.9%** | DELEVERAGE |
| Communication Services | +0.8 | POSITIVE_DIVERGENCE | **8.4%** | DELEVERAGE |
| Energy | +0.4 | POSITIVE_DIVERGENCE | **4.2%** | DELEVERAGE |
| Industrials | +0.2 | POSITIVE_DIVERGENCE | **2.2%** | DELEVERAGE |
| **Cash & Hedge** | - | - | **66.0%** | DEFENSIVE |

- **Allocation Check:** Sector Weights + Cash = **100.0%**
- **Regime Cap Profile:** SOFT_RISK_OFF_DISINFLATION
- **Regime Cap Applied:** None
- **Strategic Cash (15):** 66.0%
- **Tactical Reserve (Cap / Unallocated):** 0.0%


**Deleveraging Priority Preview:**
- 기준: Divergence → Momentum → Score → Current Weight
1. Health Care (priority_score=1.12, score=2.25, weight=6.5%, div=NEGATIVE_DIVERGENCE, mom=1)
2. Consumer Staples (priority_score=1.02, score=2.03, weight=5.8%, div=NEGATIVE_DIVERGENCE, mom=1)
3. Utilities (priority_score=-1.2, score=0.77, weight=6.9%, div=ALIGNED, mom=1)
4. Industrials (priority_score=-3.1, score=0.2, weight=2.2%, div=POSITIVE_DIVERGENCE, mom=1)
5. Energy (priority_score=-3.19, score=0.38, weight=4.2%, div=POSITIVE_DIVERGENCE, mom=1)

**Leveraging Priority Preview:**
- 기준: Score → Momentum → Positive Divergence
1. Communication Services (priority_score=4.76, score=0.76, weight=8.4%, div=POSITIVE_DIVERGENCE, mom=2)
2. Energy (priority_score=2.88, score=0.38, weight=4.2%, div=POSITIVE_DIVERGENCE, mom=1)
3. Industrials (priority_score=2.70, score=0.2, weight=2.2%, div=POSITIVE_DIVERGENCE, mom=1)
4. Utilities (priority_score=2.27, score=0.77, weight=6.9%, div=ALIGNED, mom=1)
5. Health Care (priority_score=0.75, score=2.25, weight=6.5%, div=NEGATIVE_DIVERGENCE, mom=1)
- **Divergence Adjustment:** Health Care, Consumer Staples penalized in weight sizing

### 🧬 19) Execution Layer (ETF Mapping)

| Sector | ETF | Weight | Action | Divergence | Classification |
| :--- | :---: | :---: | :--- | :--- | :--- |
| Health Care | XLV | 6.5% | DEFENSIVE_QUALITY | NEGATIVE_DIVERGENCE | FLOW_WEAK |
| Consumer Staples | XLP | 5.8% | DEFENSIVE_BUFFER | NEGATIVE_DIVERGENCE | FLOW_WEAK |
| Utilities | XLU | 6.9% | SMALL | ALIGNED | ALIGNED |
| Communication Services | XLC | 8.4% | TACTICAL_ONLY | POSITIVE_DIVERGENCE | TACTICAL_MOMENTUM_ONLY |
| Energy | XLE | 4.2% | TACTICAL_ONLY | POSITIVE_DIVERGENCE | TACTICAL_MOMENTUM_ONLY |
| Industrials | XLI | 2.2% | TACTICAL_ONLY | POSITIVE_DIVERGENCE | TACTICAL_MOMENTUM_ONLY |


### 🧬 19.5) Execution / Style Translation Layer
- **Implementation Focus:** Environment-Aware Stock Types

**Execution Notes:**
- Flow weak → avoid chasing; keep only proven leaders.
- Exposure below 45% → defensive execution; cash remains strategic asset.

**Preferred Company Traits:**
- High Free Cash Flow generators
- Net cash or low leverage balance sheets
- Stable margins / pricing power
- Low to mid beta exposure
- RAROC-friendly profile
- Cash flow visibility and earnings stability
- Market leaders with confirmed relative strength
- Smaller position sizes with strict risk budget discipline

**Risk Control / Avoid:**
- Negative FCF / cash-burn models
- High leverage / refinancing-dependent names
- Long-duration, high-multiple growth
- Rate-sensitive long-duration equities
- Flow-weak cyclicals and theory-only sector bets

---


---

## 🌐 Country ETF Risk Monitor

### BND
- **Crash?** False
- **Risk Level:** NORMAL
- **Z-Score (1d):** -0.2424288548077627
- **Z-Score (5d):** -0.49195062182313876

### EEM
- **Crash?** False
- **Risk Level:** NORMAL
- **Z-Score (1d):** -0.1770716830441862
- **Z-Score (5d):** 0.18231543807579426

### EIS
- **Crash?** False
- **Risk Level:** NORMAL
- **Z-Score (1d):** -0.5940036261800871
- **Z-Score (5d):** -0.10876901832170638

### EMB
- **Crash?** False
- **Risk Level:** NORMAL
- **Z-Score (1d):** -0.2614489405181966
- **Z-Score (5d):** 0.22591415060606335

### EWJ
- **Crash?** False
- **Risk Level:** NORMAL
- **Z-Score (1d):** -0.18264594789383135
- **Z-Score (5d):** 0.4780881173456519

### FXI
- **Crash?** False
- **Risk Level:** NORMAL
- **Z-Score (1d):** -0.8471360553671511
- **Z-Score (5d):** 1.0123539129267707

### GLD
- **Crash?** False
- **Risk Level:** NORMAL
- **Z-Score (1d):** -0.48104781633155885
- **Z-Score (5d):** -0.0970884466211685

### SPY
- **Crash?** False
- **Risk Level:** NORMAL
- **Z-Score (1d):** -0.128630459147146
- **Z-Score (5d):** 0.6263466069881963

### VXX
- **Crash?** False
- **Risk Level:** NORMAL
- **Z-Score (1d):** -0.5217738439691564
- **Z-Score (5d):** -0.7576811626911893
