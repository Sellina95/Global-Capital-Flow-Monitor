# ENGINE DIAGNOSTICS
**Date:** 2026-12-19
**Data as of:** 2026-12-18

## ⚡ Strategic War Room (통합 대응)
> **시스템 상태: ✅ STABLE**
> **판단 요약: 구조-가격-수급 정렬 / 실시간 이상징후 없음 / 데드맨 정상**

### 🕓 Intraday Historical Trigger Log
- [2026-12-18 15:28:30 KST] ALERT | SEW=DEADMAN | EVENT=NORMAL | credit=CREDIT_WATCH(3.89%) | flow=FLOW_FADE -> TRACE_BUILDING | flow_delta=4 | persistence=9 | flow_alert=TRACE_BUILDING | PortfolioAction=NONE | Cross-Asset Shock spike=2, extreme=0 | spike=2 extreme=0 | corr_break=NO | email=YES | z={'SPY': 3.1800394053289063, 'QQQ': 3.253580052790196, 'VIX': 1.9362465609462252, 'DXY': 2.338218632921258, 'WTI': -0.399721991085171}
👉 해석: 오늘 장중 데드맨/리스크 이벤트 이력이 있었으나, 현재 상태는 아래 SEW 현재값을 기준으로 별도 판단합니다.

### 🎯 Exposure Framework
- **Base Exposure (전략 기준): 49%**
- **Final Exposure (실행 기준): 49%**

- **Portfolio Stance:** REDUCE / 49%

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
  - Flow Authenticity → **REAL_ACCUMULATION** (Institutional participation appears broad and persistent.)
  - Leadership Breadth → **MEGA_CAP_SQUEEZE_RISK** (Leadership is heavily concentrated in mega-cap/AI-related names, increasing squeeze and reversal risk.)
  - Positioning Stress → **STABLE_BUT_CROWDED** (Positioning is becoming crowded, but market structure remains stable.)

## 🎯 Final Decision (War Room Override)
- **Final Action:** **REDUCE**
- **Final Exposure:** **49%**
- **Base Context:** phase=SOFT RISK-OFF / narrative=REDUCE / base_exposure=49%
- **SEW:** STABLE / NORMAL
- **Divergence:** ALIGNED / **STAY (포지션 유지)**
- **Drift:** ⚡ STRUCTURAL DRIFT / NEUTRAL / 🟢 EARLY FLOW WITHOUT SHOCK / score=6
- **Flow:** ⚡ BUILDING / score=5
- **Gamma:** 🟡 POSITIVE-TRANSITION
- **Tactical Action:** REDUCE / DEFENSIVE / MEDIUM
- **Positioning:** pos_z=-0.26
- **Warning Score:** 3 (6.5 상관관계 붕괴, 6.6 섹터 상관관계 붕괴)
- **Tactical Why:** Risk-off environment
- **Why:** SEW STABLE → 실시간 이상징후 없음 → Divergence ALIGNED → 구조·가격·수급 정렬 → Narrative Action=REDUCE 반영 → Warning Score 3+ → 공격적 확장 금지 / 총노출 추가 감산 없이 방어적 배분 → Tactical=REDUCE / Flow=⚡ BUILDING(5) / Drift=⚡ STRUCTURAL DRIFT(6) / Gamma=🟡 POSITIVE-TRANSITION → Tactical REDUCE → 방어 기조 유지 / 총노출 추가 감산 없이 배분 보수화

### 🚩 Market Regime Status
- **국면 전환 감지:** 🚨 **RISK-ON (부분 정렬)** → **SOFT RISK-OFF**
- **Structural Regime:** **TIGHTENING_GROWTH_SCARE**

---

## 📊 Daily Macro Signals

- **미국 10년물 금리**: 4.979  (+0.16% vs 4.971)
- **달러 인덱스**: 106.290  (+0.23% vs 106.050)
- **WTI 유가**: 81.250  (-0.32% vs 81.510)
- **변동성 지수 (VIX)**: 17.390 (-14.67% vs 20.380)
- **원/달러 환율**: 1338.800  (-1.06% vs 1353.200)

---

## 🧭 Strategist Commentary (Seyeon’s Filters)

### 🧩 1) Market Regime Filter
- **정의:** 지금 어떤 장(場)인지 판단하는 *시장 국면 필터*
- **추가 이유:** 같은 지표도 ‘국면’에 따라 의미가 완전히 달라지기 때문

- **VIX 레벨:** 17.39 → **Mid (Neutral/Mixed)**
- **핵심 조합(전일 대비 방향):** US10Y(↑) / DXY(↑) / VIX(↓)
- **판정:** **SOFT RISK-OFF | Flow:  (Flow Weak)**
- **근거:** Macro Narrative=TIGHTENING_GROWTH_SCARE / Policy=MIXED / Credit=WATCH

### 💧 2) Liquidity Filter (Enhanced)
- **질문:** 시장에 새 돈이 들어오는가, 말라가는가?
- **추가 이유:** US10Y/DXY/VIX는 ‘시장의 기대’를 보여주고, FCI는 ‘현실의 압박’을, Real Rates는 ‘위험을 감수할 유인’을 보여준다.

- **기대(가격) 신호:** US10Y(↑) / DXY(↑) / VIX(↓)
- **현실(FCI):** N/A (not available)
- **유인(Real Rates):** value=2.860 / level=RESTRICTIVE (유인↓) / dir(→) | as of: 2026-12-19 (latest available)
- **판정:** **LIQUIDITY TIGHTENING (유동성 축소)**
- **근거:** 금리↑+달러↑ + (FCI 압박 또는 실질금리 유인↓) → 리스크자산에 불리
- **Note:** FCI는 저빈도 금융환경 프록시로 level 중심 해석, Real Rates는 영업일 기준 변화 방향을 함께 반영함

### 🏛️ 3) Policy Filter (with Expectations)
- **질문:** 중앙은행·정책 환경은 완화인가, 긴축인가?

- **가격(현재) 신호:** US10Y(↑) / DXY(↑) / VIX(↓)
- **Policy Bias: TIGHTENING (긴축) (MODERATE, score=+1.5) | REAL_RATEΔ +0.000 / FCI value=N/A (low-frequency) / DXYΔ +0.240 / US10YΔ +0.008**
- **Expectations: dict received.**

- **판정:** **POLICY TIGHTENING (긴축)**
- **근거:** 금리↑ + 달러↑ → 긴축 압력
- **한줄요약 ~~** 구조=TIGHTENING (긴축)(MODERATE)는 참고, 가격=POLICY TIGHTENING (긴축) 중심 → 최종 POLICY TIGHTENING (긴축)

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
- **Spread as of:** 2026-12-17 (FRED latest)
- **HY_OAS level:** 3.71% → **WARM (경계)**
- **방향(전일 대비):** HY_OAS(↓) / -4.63%
- **판정:** **CREDIT WATCH**
- **근거:** 스프레드 상승 구간 진입 → 리스크 프리미엄 확대 가능 / 스프레드가 좁혀지는 중 → 공포 온도 완화
- **Note:** HY OAS는 매일 갱신되지 않을 수 있어, ‘최근 available 값’을 반영함

### 🧾 4.5) Credit Stress Filter (HYG vs LQD)
- **질문:** 크레딧 시장이 먼저 ‘리스크오프’를 말하고 있는가?
- **추가 이유:** HYG가 LQD보다 약해지면, 시장이 ‘위험을 감수할 이유가 없다’고 판단하기 시작했을 가능성
- **방향(전일 대비):** HYG(↓) / LQD(↓)
- **HYG:** today 76.040 / prev 76.260 / pct -0.29%
- **LQD:** today 103.200 / prev 103.450 / pct -0.24%
- **판정:** **CREDIT NEUTRAL**
- **근거:** HYG/LQD 방향성이 뚜렷하지 않음

### 📌 5) Directional Signals (Legacy Filters)
**추가 이유:** 개별 자산의 단기 방향성과 노이즈 강도를 구분해 과도한 해석을 방지하기 위함
- 미국 금리(US10Y) **(Strong, +0.16%)** → 완화 기대 약화/금리 부담
- DXY **(Clear, +0.23%)** → 달러 강세/신흥국 부담
- WTI **(Mild, -0.32%)** → 물가 부담 완화
- VIX **(Strong, -14.67%)** → 심리 개선/리스크온
- 원/달러(USDKRW) **(Strong, -1.06%)** → 원화 강세/수급 개선
- HYG (High Yield ETF) **(Mild, -0.29%)** → 크레딧 스트레스↑
- LQD (IG Bond ETF) **(Mild, -0.24%)** → 우량채 약세(리스크온 성향)

### 🧩 6) Cross-Asset Filter (자산군 연쇄 반응 분석)
- **추가 이유:** 단일 지표의 노이즈를 제거하고, 매크로 충격이 자산군 전반으로 확산되는 **전이 경로(Transmission Path)**를 파악하기 위함

- **금리 상승(US10Y↑)** → 실질 금리 압박 → 달러 강세(DXY↑) 유도: **신흥국 자본 유출 및 고밸류 성장주 할인율 부담 증가**
- **변동성 하락(VIX↓)** → 심리 개선(Risk-On): **자산군 전반의 위험 수용 여력(Risk Appetite) 회복 및 랠리 지속 가능성**
- **유가 하락(WTI↓)** → 물가 부담 완화: **실질 구매력 회복 및 긴축 압력 완화(Dovish Tilt) 가능성 시사**

> **[Strategic Note]:** 위 연쇄 반응이 역사적 상관관계에서 벗어날 경우, **6.5) Correlation Break Monitor**를 통해 국면 전환 여부를 정밀 판별함

### 🌊 Drift Monitor (v4)
- **정의:** 누적 흐름 + ATR 기반 강도 감지

- **SPY:** 🟢 UP | Short-term: MIXED | 1D=+1.14% / 5D=+3.12% | Strength: MEDIUM
- **WTI:** 🟡 PULLBACK | Short-term: SHORT UP | 1D=-0.56% / 5D=+4.99% | Strength: MEDIUM
- **DXY:** 🟢 UP | Short-term: SHORT DOWN | 1D=+0.37% / 5D=+0.88% | Strength: LOW
- **GOLD:** 🔴 DOWN | Short-term: SHORT UP | 1D=-1.59% / 5D=-1.83% | Strength: LOW

- **Drift Score:** 6
- **State:** **⚡ STRUCTURAL DRIFT**
- **Label:** NEUTRAL
- **SEW Combo Signal:** 🟢 EARLY FLOW WITHOUT SHOCK

- **Market Drift Summary:**
  - Equity (SPY): 🟢 UP / MIXED
  - Oil (WTI): 🟡 PULLBACK / SHORT UP
  - Dollar (DXY): 🟢 UP / SHORT DOWN
  - Gold (GOLD): 🔴 DOWN / SHORT UP

- **Drivers:**
  - SPY positive drift
  - Sector breadth expanding
  - Strong SPY continuation
  - Broad cyclical leadership

### ⚠ 6.5) Correlation Break Monitor
⚠ Market Closed / Stale Data → Correlation signals evaluated conservatively.

Correlation Break Detected:
- DXY ↑ but SPY ↑
- DXY ↑ but Technology ↑

So What?
- 결론: **공식이 깨진 구간** → 총노출 추가 감산보다 **추격 자제 + 퀄리티/리더 중심 배분**

### ⚠ 6.6) Sector Correlation Break Monitor
⚠ Market Closed / Stale Data → Sector signals evaluated conservatively.

Correlation Break Detected:
- DXY ↑ but XLK ↑

So What?
- 결론: **섹터 ‘공식’이 깨진 구간** → 총노출 추가 감산보다 **섹터 배분 보수화 + 리더 중심**

### 🧩 7) Risk Exposure Filter (숨은 리스크 분석)
- **추가 이유:** 숫자는 괜찮아 보여도 그 뒤에 숨은 리스크를 식별하기 위함

- **VIX 하락(VIX↓)** → 심리 안정: 리스크 수용 여력 개선
- **금리 상승(US10Y↑)** → 할인율 부담/유동성 압박 가능
- **달러 강세(DXY↑)** → 신흥국·원자재·원화 등 위험자산에 부담
- **유가 하락(WTI↓)** → 물가 부담 완화 가능

### 🛰️ 7.2) Geopolitical Early Warning Monitor (FX/Commodities Composite)
⚠ Market Closed / Stale Data → Price-based geo signals muted.

- **Geo Stress Score (z-composite):** **+0.10**  *(Level: NORMAL)*
- **Coverage:** 100% *(used weight: 1.30 / defined weight: 1.30)*
- **3D Avg Score:** +0.15
- **Geo Momentum:** -0.05 *(Status: FLAT)*

**Historical Pattern Match (Cosine Similarity):**
- **Closest Historical Match:** Israel_2023
- **Cosine Similarity Score:** 0.308
- **Similarity Signal:** Weak Historical Match
- **Top Similarity Matches:**
  - Israel_2023: 0.308
  - Red_Sea: 0.241
  - China_Trade_2018: 0.201
- **Top Drivers:**
  - VIX: z_used=-1.22 (z1d=-1.12, z5d=-1.36, raw_w=0.18, norm_w=0.14) → contrib=-0.17
  - USDCNH: z_used=+0.72 (z1d=-0.03, z5d=+1.85, raw_w=0.18, norm_w=0.14) → contrib=+0.10
  - GOLD: z_used=-0.51 (z1d=-0.77, z5d=-0.14, raw_w=0.12, norm_w=0.09) → contrib=-0.05
  - SEA: z_used=-1.09 (z1d=+1.36, z5d=+0.69, raw_w=0.05, norm_w=0.04) → contrib=-0.04
- **Missing/Skipped:** None
- **Sovereign Spread factors included:** KR10Y_SPREAD, JP10Y_SPREAD, DE10Y_SPREAD, IL10Y_SPREAD

**Trade Information:**
- 지정학 스트레스 프록시가 평온. 기존 매크로 레짐/리스크 예산 신호를 우선.
- 역사적 위기 패턴 유사도는 낮습니다. 현재는 **Israel_2023** 유형과 가장 가깝지만, 전면적 지정학 쇼크보다는 제한적·국지적 리스크 모니터링 구간으로 해석됩니다.
- **Country ETF Crash?** No (BND, EEM, EIS, EMB, EWJ, FXI, GLD, SPY, VXX)

### ⚡ 7.3) Pseudo Gamma Filter
- **정의:** 옵션 데이터 없이 시장의 감마 환경을 추론
- **주의:** Dealer Gamma Bias 숫자와 Pseudo Gamma State는 서로 다른 레이어

- **Pseudo Gamma State:** 🟡 POSITIVE-TRANSITION
- **Dealer Gamma Bias:** 1.51 (STABILIZING / dealer gamma proxy supportive)
- **Bias:** VIX는 안정적이나 Drift가 형성 중
- **Strategy:** 초기 방향성 관찰 / 과도한 추격 금지

- **Drift Score:** 6 (⚡ STRUCTURAL DRIFT)
- **VIX:** 17.389999389648438
- **SEW:** STABLE / NORMAL

- **🚀 Combo Signal:** 🟢 EARLY FLOW WITHOUT SHOCK

### 🏦 Institutional Flow Engine (v2-minimal)
- **정의:** 기관성 자금이 뉴스 전에 남기는 흔적을 구조적으로 탐지

- **Raw Flow State:** **⚡ BUILDING**
- **Transition State:** **FLOW_FADE**
- **Flow Delta:** -1 (prev=6 → current=5)
- **Persistence Days:** 10
- **Transition Note:** 기관성 흐름은 남아 있으나 강도 약화
- **Confidence:** **MEDIUM-HIGH**
- **Action Bias:** **WATCHLIST**

- **Drift:** ⚡ STRUCTURAL DRIFT / NEUTRAL / 🟢 EARLY FLOW WITHOUT SHOCK
- **Gamma:** 🟡 POSITIVE-TRANSITION / 🟢 EARLY FLOW WITHOUT SHOCK
- **SEW:** STABLE / NORMAL
- **Positioning (POS_Z):** -0.26
- **Validation Score:** 1 (boost applied: +1)

- **Drivers:**
  - Drift strong
  - Gamma transition
  - Leadership breadth expanding

### 🎯 8) Incentive Filter (Wall St. Logic)

**핵심 신호:** 장단기차(17.00bp) | 실질금리(2.86%) | DXY(106.29)
*(as of: RealRate: 2026-12-19 / FRED last available)*

❌ **자본이 탈출하는 곳 (Short Incentive):**
고금리(실질금리 2% 상회) 부담으로 인한 리스크 오프 신호

- **Note:** 실질금리와 달러는 자본의 '기회비용'을 결정하는 핵심 유인책입니다.

### 🔍 9) Cause Filter
- **질문:** 무엇이 이 움직임을 만들었는가?
- **핵심 신호:** 금리↑ + 달러↑ + 유가↓ + VIX↓
- **최종 판정:** **매크로 지표 혼조 속 시장 심리 개선 주도**

### 🔄 10) Direction Filter
- **질문:** 오늘 움직임은 ‘노이즈’인가 ‘의미 있는 변화’인가?
- **강도:** US10Y(Strong) / DXY(Clear) / WTI(Mild) / VIX(Strong)
- **판정:** **SIGNIFICANT MOVE (의미 있는 변화)**

### ⏳ 11) Timing Filter
- **질문:** 이 신호는 단기/중기/장기 중 어디에 더 중요하게 작용하는가?
- **가이드:**
  - 금리/달러의 ‘레벨’ 변화는 중기(수 주~수개월) 영향이 더 큼
  - VIX 급등/급락은 단기(수 일~수 주) 심리 변화에 민감
- **Today snapshot:** US10Y(4.979), DXY(106.290), VIX(17.39)

### 🏗️ 12) Structural Filter (v3)
- **질문:** 글로벌 화폐 가치와 에너지 패권 등 '판'의 변화가 있는가?
- **핵심 신호:** US10Y(↑) / DXY(↑) / GOLD(↓) / VIX(↓) / WTI(↓)
- **Meaningful Move Check:** DXY=0.22630632424630864 / GOLD=-1.5182400747026101 / US10Y=0.16093133554782985 / VIX=-14.671245801001762 / WTI=-0.3189818788078526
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
- **Input Check:** US10Y=4.979000091552734, RealYield=2.86, T10Y2Y=0.17, WTI=81.25, DXY=106.29000091552734, LiquidityDir=UP, CreditCalm=True, HY_OAS=3.71, DriftLabel=NEUTRAL, FredAsof=2026-12-18

📌 Shadow Note: This filter is observation-only and does not affect Final Exposure, Phase, or Sector Allocation.




### 12.8) Positioning Stress Filter [SHADOW]

- **Score:** 2
- **Label:** STABLE_BUT_CROWDED
- **Strategic Interpretation:** Positioning is becoming crowded, but market structure remains stable.

**Positioning Notes**
- Term Structure: VIX3M-VIX=2.90 → healthy contango / stable structure
- Short-Term Hedge: VIX9D/VIX=0.82 → calm front-end hedge
- Gamma Structure: Positive gamma extreme → dealer-supported squeeze risk
- Positioning: Neutral positioning

📌 Shadow Note: This filter estimates whether current market behavior reflects structural participation or unstable positioning stress (squeeze / unwind / panic). No impact on Final Exposure or Phase, but used as context for Sector Allocation risk controls.



### 12.6) Flow Authenticity Filter [SHADOW]
- **Score:** 4
- **Label:** REAL_ACCUMULATION
- **Strategic Interpretation:** Institutional participation appears broad and persistent.
- **Breadth / Participation:** 0
- **Breadth Note:** RSP-SPY return spread=0.01%p → neutral breadth
- **Nasdaq Breadth Note:** QQQE-QQQ return spread=-0.07%p → neutral Nasdaq breadth
- **Positioning / Gamma:** 0
- **Credit Confirmation:** 2
- **Macro Participation:** 2

📌 Shadow Note: This filter estimates whether upside is driven by real accumulation or short-covering. No impact on Final Exposure, Phase, or Allocation.



### 12.7) Leadership Breadth Filter [SHADOW]
- **Score:** -3
- **Label:** MEGA_CAP_SQUEEZE_RISK
- **Strategic Interpretation:** Leadership is heavily concentrated in mega-cap/AI-related names, increasing squeeze and reversal risk.

**Leadership Notes**
- QQQ-SPY spread=0.43%p → growth leadership
- SMH-QQQ spread=-1.08%p → AI/tech rally not semiconductor-broad
- SOXX-QQQ spread=-1.60%p → chip breadth lagging
- IWM-SPY spread=-0.43%p → small-cap lag, narrow leadership risk
- XLF-SPY spread=0.07%p → sector diffusion neutral
- XLI-SPY spread=0.28%p → sector diffusion neutral
- XLY-SPY spread=0.86%p → sector diffusion positive

📌 Shadow Note: This filter checks whether leadership is broadening beyond mega-cap tech/AI. No impact on Final Exposure or Phase, but used as context for Sector Allocation risk controls.


### 🧠 13) Narrative Engine (v2 + Risk Budget + Drift)
- **정의:** 구조·심리·크레딧·유동성·국면을 통합해 오늘의 리스크 액션을 결정
- **추가 이유:** 지표는 많지만 전략가는 결국 ‘리스크를 늘릴지/줄일지/유지할지’를 판단해야 하기 때문

- **Structure Bias:** Policy Bias: TIGHTENING (긴축) (MODERATE, score=+1.5) | REAL_RATEΔ +0.000 / FCI value=N/A (low-frequency) / DXYΔ +0.240 / US10YΔ +0.008 (정상)
- **Sentiment (Fear&Greed):** 45.668235142723624 (NEUTRAL)
- **Credit Calm:** True
- **Liquidity (NET_LIQ):** UP (MID)
- **Structural Regime:** TIGHTENING_GROWTH_SCARE
- **Operational Phase:** SOFT RISK-OFF (Cap: 50)
- **Macro Tilt:** -8
- **Drift:** ⚡ STRUCTURAL DRIFT / NEUTRAL / 🟢 EARLY FLOW WITHOUT SHOCK
- **Drift Score:** 6
- **Flow Score:** 5
- **Flow Continuity:** CONFIRMED_FLOW → ⚡ BUILDING (FLOW_PERSISTENCE, tilt=+1)
- **Flow Regime Tilt:** +4 / Flow-Gamma Tilt: +2

- **🎯 Final Risk Action:** **REDUCE**
- **Risk Budget (0~100):** **50**
- **Narrative:** 구조=TIGHTENING / 심리=NEUTRAL / 유동성=증가/중간 / 크레딧=안정 / 드리프트=⚡ STRUCTURAL DRIFT (NEUTRAL) / 수급=-0.26 → Phase=SOFT RISK-OFF

### ⚠ 14) Divergence Monitor (Macro vs Positioning)
- **추가이유:** 시장 가격과 정책 사이의 괴리 및 수급의 '질'을 파악하여 폭발적 반전 가능성 진단
- **핵심질문:** 정책은 이런데 주가는 왜 반대로 가지?(Anomaly) 그 뒤에 숨은 수급 주체(CTA, Dealer)들은 지금 어떤 상태인가?

- **Structure(3번):** `TIGHTENING` | **Price(Regime):** `SOFT RISK-OFF` | **Bucket:** `RISK-OFF` | **VIX:** `17.39`
- **Positioning Data:** Z-Score: `-0.26` (>1.8 시 Run) | Gamma: `1.51` (<0.5 시 Run) | CTA: `-1.0` (추세 변곡점 확인)
- **Status:** **ALIGNED** -> **해석:** 구조와 가격, 수급이 조화를 이루며 추세 유지 중
- **Action Signal:** 🚨 **STAY (포지션 유지)**

### 🎯 15) Volatility-Controlled Exposure (v3.2)
- **정의:** 13번 Risk Budget 실행 브레이크 레이어
- **추가 이유:** 전략 판단(13) 이후 실제 진입 강도를 조절하기 위함

- **Base Risk Budget (13):** 50
- **VIX Level:** 17.39 (NORMAL) | **Change:** -14.67%
- **Positioning Layer:** ⚠️ Positive Gamma(1.51), Bearish CTA(-1.0)
- **Brake Drivers:** ⚠️ Bearish CTA

- **📊 Recommended Exposure:** **49%**

### 🎨 16) Style Tilt (v1.1)
- **정의:** Macro 구조 기반 스타일 기울기 판단
- **추가 이유:** 같은 Risk-On이라도 어떤 유형의 자산이 유리한지 구분

- **Growth vs Value:** **VALUE TILT**
- **Duration Tilt:** **SHORT DURATION FAVORED**
- **Cyclical vs Defensive:** **NEUTRAL**

### 🧩 17) Factor Layer (v1)
- **정의:** 시장을 움직이는 핵심 위험 요인 판별
- **추가 이유:** 자금이 무엇에 민감하게 반응하는지 파악

- **Duration Factor:** SHORT DURATION FAVORED
- **Inflation Factor:** NEUTRAL
- **USD Factor:** NEUTRAL
- **Credit Factor:** CREDIT SUPPORTIVE

### 🏭 18) Sector Allocation Engine (v3.3)

**Context:** phase=SOFT RISK-OFF / T10Y2Y=0.17 (FLAT / FRAGILE) / VIX=17.39 (VOLATILITY NORMAL) / liquidity=UP-MID / credit=True

**Signal Priority:** VOL > LIQ > CURVE > CREDIT > PHASE > FLOW > MOM

**Macro Profile:** SOFT_RISK_OFF_DISINFLATION
**Macro Inputs Debug:** phase=SOFT RISK-OFF / us10y_pct=+0.16% / dxy_pct=+0.23% / wti_pct=-0.32% / vix=17.39 / liq_easy=True / liq_tight=False / credit_calm=True / flow_score=5

**Flow Overlay:** flow_score=5 / flow_state=⚡ BUILDING / drift_label=NEUTRAL / gamma=🟡 POSITIVE-TRANSITION
**Flow Notes:** NEUTRAL + FLOW ACTIVE → XLK/XLI 소폭 가점 | Gamma POSITIVE → 리더 섹터 가점

**Overweight:** Technology, Health Care, Consumer Staples, Communication Services, Industrials, Consumer Discretionary, Financials, Real Estate

**Underweight:** Utilities, Energy

**Scoreboard:**
- Technology: +1.9  (+2 LIQ, +0.5 PHASE, +1.5 FLOW, -1 MOM, = +1.9)
- Health Care: +1.4  (+1 CURVE, +1.2 PHASE, +1 MOM, = +1.4)
- Consumer Staples: +1.3  (+1 CURVE, +0.8 PHASE, +1 MOM, = +1.3)
- Communication Services: +0.9  (+2 MOM, = +0.9)
- Industrials: +0.4  (+1.5 LIQ, -0.5 PHASE, +1 FLOW, +1 MOM, = +0.4)
- Consumer Discretionary: +0.3  (+1.5 LIQ, -0.5 PHASE, +1 MOM, = +0.3)
- Financials: +0.1  (+1 LIQ, = +0.1)
- Real Estate: +0.1  (+2 MOM, = +0.1)
- Energy: -0.2  (-1 MOM, = -0.2)
- Utilities: -0.4  (-1 LIQ, +1 MOM, = -0.4)

**Rationale (Why the score exists: 섹터 점수의 핵심 드라이버)**
- OW Technology: FLOW_WEAK → 이론상 우호하나 실제 자금 유입 확인 부족
- OW Technology: +2: 유동성 완화 → 성장주/베타 우호
- OW Technology: +0.5: Soft Risk-Off Disinflation → 금리 안정으로 리더 섹터 일부 유지
- OW Health Care: FLOW_WEAK → 이론상 우호하나 실제 자금 유입 확인 부족
- OW Health Care: +1: 플랫 커브(0.17) → 방어/퀄리티 선호
- OW Health Care: +1.2: Soft Risk-Off Disinflation → 금리 안정/퀄리티 방어 우위
- OW Consumer Staples: +1: 플랫 커브(0.17) → 경기 민감도 낮은 섹터 선호
- OW Consumer Staples: +0.8: Soft Risk-Off Disinflation → 필수소비 방어 보완
- OW Communication Services: TACTICAL_MOMENTUM_ONLY → 거시 근거 약하지만 단기 리더십 존재
- OW Communication Services: +2: Relative Strength 강세 (vs SPY) → 자금 유입 확인
- UW Utilities: +1: Relative Strength 강세 (vs SPY) → 자금 유입 확인
- UW Utilities: -1: 유동성 완화 → 방어주 상대매력 저하

**Regime Controller:**
- BALANCED (avg_divergence=-0.26, dispersion=1.30)
- Correlation Break: True / Type=MACRO_TIGHTENING_TECH_RALLY
- Break Reasons: DXY ↑ but SPY ↑ | DXY ↑ but Technology ↑ | DXY ↑ but XLK ↑
- Interpretation: 소프트 리스크오프 / 디스인플레이션 / 선택적 성장 허용

**Divergence / Classification Monitor (Theory vs Flow alignment: 이론과 실제 자금흐름 정렬 여부)**
- Technology: FLOW_WEAK (theory=+2.5, flow=-0.2, final=+1.9)
- Health Care: FLOW_WEAK (theory=+2.2, flow=+0.7, final=+1.4)
- Communication Services: TACTICAL_MOMENTUM_ONLY (theory=+0.0, flow=+1.4, final=+0.9)
- Real Estate: TACTICAL_MOMENTUM_ONLY (theory=+0.0, flow=+1.4, final=+0.1)
- Materials: NEUTRAL (theory=+0.0, flow=+0.0, final=+0.0)

### 💰 18.5) Tactical Asset Allocation (Execution Weight)
- **Strategic Exposure (15):** **49.0%** → **Regime Adjusted:** **49.0%**
- **Exposure Override:** BALANCED → Sector Weight Only (No Exposure Change)

| Sector | Score | Divergence | **Weight in Portfolio** | **Action** |
| :--- | :---: | :---: | :---: | :--- |
| Health Care | +1.4 | NEGATIVE_DIVERGENCE | **9.7%** | HOLD |
| Consumer Staples | +1.3 | ALIGNED | **5.8%** | HOLD |
| Communication Services | +0.9 | POSITIVE_DIVERGENCE | **0.0%** | NEW |
| Industrials | +0.4 | ALIGNED | **0.0%** | NEW |
| Financials | +0.1 | ALIGNED | **0.0%** | NEW |
| **Cash & Hedge** | - | - | **82.4%** | DEFENSIVE |

- **Allocation Check:** Sector Weights + Cash = **100.0%**
- **Regime Cap Profile:** SOFT_RISK_OFF_DISINFLATION
- **Participation / Quality Cap Applied:**
  - Technology: 10.7% → 10.0% (-0.7%)
- **Strategic Cash (15):** 51.0%
- **Tactical Reserve (Cap / Unallocated):** 31.4%


**Deleveraging Priority Preview:**
- 기준: Divergence → Momentum → Score → Current Weight
1. Health Care (priority_score=3.43, score=1.38, weight=9.7%, div=NEGATIVE_DIVERGENCE, mom=1)
2. Utilities (priority_score=0.55, score=-0.37, weight=2.1%, div=ALIGNED, mom=0)
3. Energy (priority_score=0.33, score=-0.22, weight=0.0%, div=ALIGNED, mom=0)
4. Materials (priority_score=0.0, score=0.0, weight=0.0%, div=ALIGNED, mom=0)
5. Financials (priority_score=-0.04, score=0.09, weight=0.0%, div=ALIGNED, mom=0)

**Leveraging Priority Preview:**
- 기준: Score → Momentum → Positive Divergence
1. Communication Services (priority_score=4.87, score=0.87, weight=0.0%, div=POSITIVE_DIVERGENCE, mom=2)
2. Consumer Staples (priority_score=2.78, score=1.28, weight=5.8%, div=ALIGNED, mom=1)
3. Industrials (priority_score=1.90, score=0.4, weight=0.0%, div=ALIGNED, mom=1)
4. Financials (priority_score=0.09, score=0.09, weight=0.0%, div=ALIGNED, mom=0)
5. Materials (priority_score=0.00, score=0.0, weight=0.0%, div=ALIGNED, mom=0)
- **Divergence Adjustment:** Technology, Health Care penalized in weight sizing

### 🧬 19) Execution Layer (ETF Mapping)

| Sector | ETF | Weight | Action | Divergence | Classification |
| :--- | :---: | :---: | :--- | :--- | :--- |
| Consumer Staples | XLP | 5.8% | DEFENSIVE_BUFFER | ALIGNED | ALIGNED |
| Health Care | XLV | 9.7% | DEFENSIVE_QUALITY | NEGATIVE_DIVERGENCE | FLOW_WEAK |
| Utilities | XLU | 2.1% | MICRO | ALIGNED | ALIGNED |


### 🧬 19.5) Execution / Style Translation Layer
- **Implementation Focus:** Environment-Aware Stock Types

**Execution Notes:**
- Flow building → selective expansion allowed if risk controls remain stable.

**Preferred Company Traits:**
- Cash flow visibility and earnings stability
- High-conviction leaders with cross-asset confirmation

**Risk Control / Avoid:**
- Rate-sensitive long-duration equities

---


---

## 🌐 Country ETF Risk Monitor

### BND
- **Crash?** False
- **Risk Level:** NORMAL
- **Z-Score (1d):** 0.28421412033066484
- **Z-Score (5d):** -1.051333609555196

### EEM
- **Crash?** False
- **Risk Level:** NORMAL
- **Z-Score (1d):** -0.29051460031157533
- **Z-Score (5d):** 0.6415298918048631

### EIS
- **Crash?** False
- **Risk Level:** NORMAL
- **Z-Score (1d):** 0.11452539662968128
- **Z-Score (5d):** 0.7809661362577865

### EMB
- **Crash?** False
- **Risk Level:** NORMAL
- **Z-Score (1d):** 0.5795101108333985
- **Z-Score (5d):** 0.28854127882603675

### EWJ
- **Crash?** False
- **Risk Level:** NORMAL
- **Z-Score (1d):** 0.2487997099883968
- **Z-Score (5d):** 0.9504592322225734

### FXI
- **Crash?** False
- **Risk Level:** NORMAL
- **Z-Score (1d):** 0.6045133876241777
- **Z-Score (5d):** -0.007698897959109482

### GLD
- **Crash?** False
- **Risk Level:** NORMAL
- **Z-Score (1d):** -0.7460752557854246
- **Z-Score (5d):** -0.20744057701582944

### SPY
- **Crash?** False
- **Risk Level:** NORMAL
- **Z-Score (1d):** 1.1005097162117925
- **Z-Score (5d):** 1.6659768782749333

### VXX
- **Crash?** False
- **Risk Level:** NORMAL
- **Z-Score (1d):** -0.7853740295080675
- **Z-Score (5d):** -1.3091470380700752
