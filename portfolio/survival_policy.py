"""
생존 우선 비중 규칙 (연습용). 실제 포트폴리오 결정에는 쓰이지 않는다.

1. 위험 신호가 켜지면 평균과 비용을 따지지 않고 바로 줄인다 (70% -> 40% -> 20%).
   신호가 켜져 있는 동안은 회복으로 보지 않는다. 신호가 꺼진 거래일마다 한 단계씩 돌아간다.
2. 평소에는 5일 평균 목표와 10%p 이상 벌어질 때만, 차이의 절반만 거래한다.
3. 역대 최고점에서 떨어진 정도에 따라 주식 상한을 정한다. 평소 28%, -3%부터 16%,
   -6%부터 5%, -8.5%부터 0%. 선보다 1%p 더 회복하고 위험 신호도 꺼져 있으면
   하루에 한 단계씩 돌아간다.
   -8.5%의 0%는 "멈춤"이다. 현금 이자만으로 -7.5%까지 회복하지 않는 한 스스로 다시 사지
   않으며, 금리가 낮으면 몇 년이 걸릴 수 있다. 다시 시작할지는 Owner가 정한다.
   상한은 25% 폭락이 하루에 와도 최고점 대비 손실이 10% 안에 들도록 잡았다.
4. 섹터 구성은 한 달에 한 번만 바꾼다.

시간 순서: d일 리포트로 정한 비중은 d일 종가에 거래하고, 다음 거래일부터 수익이 생긴다.
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, List, Mapping, Optional, Sequence, Tuple


@dataclass(frozen=True)
class SurvivalPolicy:
    danger_steps: Tuple[float, ...] = (0.70, 0.40, 0.20)
    average_days: int = 5
    band: float = 10.0
    trade_fraction: float = 0.5
    # (최고점 대비 하락, 주식 상한 %)
    loss_stages: Tuple[Tuple[float, float], ...] = ((0.0, 28.0), (0.03, 16.0), (0.06, 5.0), (0.085, 0.0))
    recovery_gap: float = 0.01
    cost_one_way: float = 0.0005


@dataclass(frozen=True)
class DailyInput:
    date: str
    exposure: float  # 위험 처리 전 목표 주식 비중(%)
    danger: bool
    mix: Mapping[str, float]  # ETF별 상대 비중. 비어 있으면 직전 구성을 쓴다.


def next_loss_stage(stage: int, drawdown: float, danger: bool, policy: SurvivalPolicy) -> int:
    """drawdown은 양수(0.03 = 최고점보다 3% 낮음)."""
    stages = policy.loss_stages
    if stage > 0 and not danger and drawdown < stages[stage][0] - policy.recovery_gap:
        return stage - 1
    while stage + 1 < len(stages) and drawdown >= stages[stage + 1][0]:
        stage += 1
    return stage


def next_exposure(
    held: float, wish: float, average: float, danger: bool, cap: float, policy: SurvivalPolicy
) -> float:
    if average > held:  # 평균에는 위험 전의 높은 목표가 남아 있다. 오늘 목표보다 많이 사지 않는다.
        average = max(held, min(average, wish))
    average = min(average, cap)
    # 상한이 낮은 단계에서는 거래 문턱도 낮춰야 다시 들어갈 수 있다.
    band = min(policy.band, cap / 2)
    if danger:  # 줄이기만 하고, 평균이 아직 높아도 절대 늘리지 않는다
        held = min(held, wish, cap)
    elif held > cap:
        held = cap
    elif average != held and abs(average - held) >= band:
        held += (average - held) * policy.trade_fraction
    elif average == 0 and held < policy.band:
        held = 0.0
    return round(held, 1)


def _normalized(mix: Mapping[str, float]) -> Dict[str, float]:
    total = sum(v for v in mix.values() if v > 0)
    return {k: v / total for k, v in mix.items() if v > 0} if total > 0 else {}


def run(
    inputs: Sequence[DailyInput],
    returns: Mapping[str, Mapping[str, float]],
    cash_returns: Optional[Mapping[str, float]] = None,
    policy: SurvivalPolicy = SurvivalPolicy(),
) -> List[dict]:
    """거래일 순서의 입력 전체를 처음부터 다시 계산한다. 다시 실행해도 결과가 같다."""
    cash_returns = cash_returns or {}
    rows: List[dict] = []
    wishes: List[float] = []
    nav = peak = 1.0
    level, stage, held = 0, 0, 0.0
    mix: Dict[str, float] = {}
    latest_mix: Dict[str, float] = {}
    pending: Dict[str, float] = {}  # 어제 종가에 거래를 마친 비중
    before: Dict[str, float] = {}

    for i, day in enumerate(inputs):
        if i and day.date <= inputs[i - 1].date:
            raise ValueError(f"dates must increase: {day.date}")

        # 어제 종가에 거래한 비중이 오늘 수익을 낸다.
        cost = policy.cost_one_way * sum(
            abs(pending.get(k, 0.0) - before.get(k, 0.0)) for k in {*pending, *before}
        )
        gain = 0.0
        for ticker, weight in pending.items():
            if day.date not in returns.get(ticker, {}):
                raise ValueError(f"no return for {ticker} on {day.date}")
            gain += weight * returns[ticker][day.date]
        gain += (1.0 - sum(pending.values())) * cash_returns.get(day.date, 0.0)
        if i:
            nav *= 1.0 + gain - cost
        before = pending
        # 오늘 리포트는 어제까지의 손익만 안다.
        known_nav = rows[-1]["nav"] if rows else 1.0
        peak = max(peak, known_nav)

        steps = policy.danger_steps
        level = min(level + 1, len(steps)) if day.danger else max(level - 1, 0)
        wish = round(max(0.0, min(100.0, day.exposure * (steps[level - 1] if level else 1.0))))
        wishes.append(wish)
        recent = wishes[-policy.average_days:]
        stage = next_loss_stage(stage, 1.0 - known_nav / peak, day.danger, policy)
        cap = policy.loss_stages[stage][1]
        held = next_exposure(held, wish, sum(recent) / len(recent), day.danger, cap, policy)

        new_month = bool(rows) and day.date[:7] != rows[-1]["date"][:7]
        latest_mix = _normalized(day.mix) or latest_mix
        if new_month or not mix:
            mix = latest_mix
        if not mix:
            held = 0.0
        pending = {k: held / 100.0 * v for k, v in mix.items()}

        rows.append({
            "date": day.date, "wish": wish, "danger": day.danger, "stage": stage, "cap": cap,
            "exposure": held, "cash": round(100.0 - held, 1), "day_cost": cost, "nav": nav,
            "drawdown": nav / max(peak, nav) - 1.0,
            "weights": {k: round(v * 100, 2) for k, v in pending.items() if v > 0},
        })
    return rows
