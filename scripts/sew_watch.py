"""SEW live watch: check the market every five minutes while it is open.

It only sends email. It never changes exposure or any portfolio file.

Emails
  SHOCK     3 or more of 5 groups (stocks, VIX, high-yield credit, dollar, oil)
            have moved at least 2 normal days' worth since yesterday's close,
            and stocks, VIX or credit is moving in the bad direction.
            SPY down 3% since yesterday's close is enough on its own.
            One per day, plus a second one if it reaches 4 normal days' worth.
  DROP      SPY is 5%, 10% or 20% below its highest close of the last 252
            sessions. One per step, armed again above -2%.
  CREDIT    HY OAS is at 4% and rising, or widened 0.5 points in 5 readings.
            Again at 6%. Not repeated until it calms down.
  POSITION  SP500_POS_Z is beyond +-2 (or its slope beyond +-0.5).
            Not repeated until it is back inside +-1.5.
  BLIND     no usable prices for 30 minutes while the market is open.
  COVERAGE  after the close, fewer than 80% of the possible checks were made.

Commands
  start   check credit and positioning, then say whether a watch is needed
  watch   wait for the open, check until the close or until the time budget ends

sew-monitor.yml lets only one `start` and one `watch` run at a time. Each writes
its own state file, so they never undo each other.
"""
from __future__ import annotations

import argparse
import json
import os
import subprocess
import time
from datetime import date, timedelta
from pathlib import Path
from zoneinfo import ZoneInfo

import pandas as pd
import requests
import yfinance as yf

from scripts.report_gate import is_market_holiday

ROOT = Path(__file__).resolve().parents[1]
STATE_PATH = ROOT / "insights" / "sew_watch_state.json"  # written by watch only
CONTEXT_STATE_PATH = ROOT / "insights" / "sew_context_state.json"  # written by start only
ALERTS_LOG = ROOT / "insights" / "alerts.log"
EVENTS_LOG = ROOT / "insights" / "sew_events.log"
CREDIT_CSV = ROOT / "data" / "credit_spread_data.csv"
CONTEXT_CSV = ROOT / "data" / "market_data_history.csv"

NEW_YORK = ZoneInfo("America/New_York")
SEOUL = ZoneInfo("Asia/Seoul")

TICKERS = {"SPY": "SPY", "QQQ": "QQQ", "VIX": "^VIX", "HYG": "HYG", "DXY": "UUP", "WTI": "USO"}
LABELS = {
    "SPY": "미국 주식 (SPY)",
    "QQQ": "나스닥 (QQQ)",
    "VIX": "공포지수 (VIX)",
    "HYG": "고위험 회사채 (HYG)",
    "DXY": "달러 (UUP)",
    "WTI": "유가 (USO)",
}

SHOCK_SIGMA = {1: 2.0, 2: 4.0}
SHOCK_MIN_GROUPS = 3
SPY_PLAIN_DROP = -3.0  # percent since yesterday's close
DROP_STEPS = (-5.0, -10.0, -20.0)  # percent below the high
DROP_REARM = -2.0
HIGH_SESSIONS = 252
CHECK_SECONDS = 300
FRESH_MINUTES = 30
BLIND_CHECKS = 6
MIN_COVERAGE = 0.8
# Yahoo needs a few minutes to show the first bar of the day.
FIRST_CHECK_DELAY = pd.Timedelta(minutes=5)
START_WINDOW = pd.Timedelta(hours=8)

# Subjects that could not be sent. The run ends red, so GitHub sends its own mail.
unsent: set[str] = set()


# ---------------------------------------------------------------- session
def session_bounds(day: date) -> tuple[pd.Timestamp, pd.Timestamp] | None:
    """Regular US session of that New York date, or None when it is closed."""
    if day.weekday() >= 5 or is_market_holiday(day):
        return None
    thanksgiving = pd.Timestamp(day.year, 11, 1) + pd.offsets.WeekOfMonth(week=3, weekday=3)
    early = (
        (day.month, day.day) in {(7, 3), (12, 24)}
        or day == (thanksgiving + pd.Timedelta(days=1)).date()
    )
    start = pd.Timestamp(f"{day} 09:30", tz=NEW_YORK)
    end = pd.Timestamp(f"{day} {'13:00' if early else '16:00'}", tz=NEW_YORK)
    return start, end


def last_closed_session(now: pd.Timestamp) -> tuple[pd.Timestamp, pd.Timestamp]:
    day = now.tz_convert(NEW_YORK).date()
    while True:
        bounds = session_bounds(day)
        if bounds is not None and bounds[1] <= now:
            return bounds
        day -= timedelta(days=1)


def needs_watch(now: pd.Timestamp) -> bool:
    bounds = session_bounds(now.tz_convert(NEW_YORK).date())
    return bounds is not None and bounds[0] - START_WINDOW <= now < bounds[1]


# ---------------------------------------------------------------- shock
def fetch_moves(now: pd.Timestamp) -> dict[str, dict[str, float]]:
    """Move since yesterday's close and its size in normal days, per asset."""
    names = list(TICKERS.values())
    daily = yf.download(names, period="2y", interval="1d", auto_adjust=True, progress=False)["Close"]
    live = yf.download(names, period="1d", interval="5m", auto_adjust=True, progress=False)["Close"]
    today = now.tz_convert(NEW_YORK).date()

    moves = {}
    for name, ticker in TICKERS.items():
        if ticker not in daily or ticker not in live:
            continue
        past = daily[ticker].dropna()
        past = past[[stamp.date() < today for stamp in past.index]]
        bars = live[ticker].dropna()
        if len(past) < 61 or bars.empty:
            continue
        last_bar = bars.index[-1]
        if last_bar.tz_convert(NEW_YORK).date() != today or now - last_bar > pd.Timedelta(minutes=FRESH_MINUTES):
            continue
        sigma = past.pct_change().tail(60).std()
        if not sigma > 0:
            continue
        change = bars.iloc[-1] / past.iloc[-1] - 1
        moves[name] = {"price": float(bars.iloc[-1]), "pct": float(change * 100), "size": float(change / sigma)}
        if len(past) >= HIGH_SESSIONS:
            high = past.tail(HIGH_SESSIONS).max()
            moves[name]["from_high"] = float((bars.iloc[-1] / high - 1) * 100)
    return moves


def group_level(moves: dict[str, dict[str, float]]) -> int:
    """Several groups at once: 0 = quiet, 1 = shock, 2 = severe shock."""
    size = {name: move["size"] for name, move in moves.items()}
    level = 0
    for candidate, limit in SHOCK_SIGMA.items():
        stocks = min(size.get("SPY", 0), size.get("QQQ", 0)) <= -limit
        fear = size.get("VIX", 0) >= limit
        credit = size.get("HYG", 0) <= -limit
        dollar = abs(size.get("DXY", 0)) >= limit
        oil = abs(size.get("WTI", 0)) >= limit
        if sum([stocks, fear, credit, dollar, oil]) >= SHOCK_MIN_GROUPS and (stocks or fear or credit):
            level = candidate
    return level


def shock_level(moves: dict[str, dict[str, float]]) -> int:
    """The several-groups rule, or a plain large fall of SPY."""
    plain = "SPY" in moves and moves["SPY"]["pct"] <= SPY_PLAIN_DROP
    return max(group_level(moves), int(plain))


def drop_step(from_high: float, previous: int) -> int:
    """How many DROP_STEPS were reached. Kept until SPY is back near its high."""
    if from_high > DROP_REARM:
        return 0
    return max(previous, sum(from_high <= step for step in DROP_STEPS))


# ---------------------------------------------------------------- credit, positioning
def credit_level(readings: pd.Series, previous: int) -> int:
    """0 = calm, 1 = stress, 2 = crisis. Stays up until spreads calm down."""
    if len(readings) < 6:
        return previous
    latest = readings.iloc[-1]
    widening = latest - readings.iloc[-6]
    if latest >= 6.0:
        return 2
    if previous and (latest >= 3.75 or widening >= 0.2):
        # A crisis stays a crisis until 5.5, so 5.9 -> 6.1 does not mail again.
        return 2 if previous == 2 and latest >= 5.5 else 1
    if (latest >= 4.0 and latest > readings.iloc[-2]) or widening >= 0.5:
        return 1
    return 0


def position_level(readings: pd.Series, previous: int) -> int:
    if readings.empty:
        return previous
    latest = readings.iloc[-1]
    slope = (latest - readings.iloc[-3]) / 2 if len(readings) >= 3 else 0.0
    if abs(latest) > 2.0 or abs(slope) > 0.5:
        return 1
    return 1 if previous and abs(latest) >= 1.5 else 0


def read_column(path: Path, column: str) -> pd.Series:
    frame = pd.read_csv(path, usecols=["date", column])
    values = pd.to_numeric(frame[column], errors="coerce")
    values.index = frame["date"].astype(str)
    return values.dropna()


def check_context(state: dict) -> None:
    """Credit and positioning data only change once a day, with the report."""
    credit = read_column(CREDIT_CSV, "HY_OAS")
    level = credit_level(credit, state["credit_level"])
    if level > state["credit_level"]:
        title = "신용위기 수준" if level == 2 else "신용시장 스트레스"
        sent = send_email(
            f"⚠️ [SEW 신용] {title}: 하이일드 스프레드 {credit.iloc[-1]:.2f}%",
            f"고위험 회사채의 추가 금리(하이일드 스프레드)가 비정상적으로 올랐습니다.\n\n"
            f"- 지금: {credit.iloc[-1]:.2f}% ({credit.index[-1]} 기준)\n"
            f"- 5번 전 발표값: {credit.iloc[-6]:.2f}%\n"
            f"- 기준: 4% 이상에서 상승, 또는 5번 사이 0.5%p 이상 확대, 또는 6% 이상",
        )
        if not sent:
            level = state["credit_level"]
    state["credit_level"] = level

    position = read_column(CONTEXT_CSV, "SP500_POS_Z")
    level = position_level(position, state["position_level"])
    if level > state["position_level"]:
        latest = position.iloc[-1]
        sent = send_email(
            f"⚠️ [SEW 쏠림] S&P500 쏠림 점수 {latest:+.2f}",
            f"S&P500 쏠림 점수(POS_Z)가 평소 범위를 벗어났습니다.\n"
            "이 점수는 실제 투자자 보유량이 아니라 1년치 가격으로 계산한 값입니다.\n\n"
            f"- 지금: {latest:+.2f} ({position.index[-1]} 기준)\n"
            f"- 기준: ±2 초과, 또는 하루 0.5 넘게 빠르게 변화\n"
            f"- 플러스는 지나치게 오른 쪽, 마이너스는 지나치게 내린 쪽입니다.",
        )
        if not sent:
            level = state["position_level"]
    state["position_level"] = level


# ---------------------------------------------------------------- email, files
def send_email(subject: str, body: str) -> bool:
    footer = "\n\nSEW는 알림만 보냅니다. 포트폴리오 비중은 바꾸지 않습니다."
    try:
        response = requests.post(
            "https://api.resend.com/emails",
            headers={"Authorization": f"Bearer {os.environ['RESEND_API_KEY']}"},
            json={
                "from": os.environ["RESEND_FROM"],
                "to": [os.environ["RESEND_TO"]],
                "subject": subject,
                "text": body + footer,
            },
            timeout=15,
        )
        response.raise_for_status()
    except (KeyError, requests.RequestException) as error:
        # Never print the error text: it can carry the address.
        print(f"[SEW] email NOT sent ({type(error).__name__}): {subject}")
        unsent.add(subject)
        return False
    print(f"[SEW] email sent: {subject}")
    unsent.discard(subject)
    return True


def read_state(path: Path, state: dict) -> dict:
    """The defaults in `state`, updated with what the file knows about them."""
    if path.exists():
        saved = json.loads(path.read_text(encoding="utf-8"))
        state.update({key: value for key, value in saved.items() if key in state})
    return state


def load_state() -> dict:
    return read_state(STATE_PATH, {
        "session": None, "shock_level": 0, "blind_sent": False, "checks": 0, "drop_step": None, "closed": None,
    })


def load_context_state() -> dict:
    return read_state(CONTEXT_STATE_PATH, {"credit_level": 0, "position_level": 0, "started": False})


def save_state(path: Path, state: dict) -> None:
    path.write_text(json.dumps(state, indent=2) + "\n", encoding="utf-8")


def log_line(now: pd.Timestamp, text: str) -> None:
    with ALERTS_LOG.open("a", encoding="utf-8") as handle:
        handle.write(f"[{now.tz_convert(SEOUL):%Y-%m-%d %H:%M:%S} KST] {text}\n")


def log_event(now: pd.Timestamp, transition: str, event: str, reason: str) -> None:
    """The live page shows the last line of this file."""
    with EVENTS_LOG.open("a", encoding="utf-8") as handle:
        handle.write(
            f"{now.tz_convert('UTC').isoformat(timespec='seconds')} | {now.tz_convert(SEOUL).isoformat(timespec='seconds')} | "
            f"DEADMAN | {transition} | {event} | {reason}\n"
        )


def publish(*paths: Path) -> bool:
    """Commit these files and push, keeping whatever others pushed."""
    def git(*args: str) -> bool:
        return subprocess.run(["git", *args], cwd=ROOT).returncode == 0

    git("add", *map(str, paths))
    if not git("diff", "--cached", "--quiet"):
        git("commit", "-m", "Update SEW lifecycle log")
    for _ in range(3):
        if git("push"):
            return True
        # Log files keep both sides (merge=union). Elsewhere a conflict is
        # settled with our own copy, which a rebase calls "theirs".
        if not git("pull", "--rebase", "-X", "theirs"):
            git("rebase", "--abort")
    print("[SEW] push failed")
    return False


def publish_watch(state: dict) -> bool:
    save_state(STATE_PATH, state)
    return publish(STATE_PATH, ALERTS_LOG, EVENTS_LOG)


# ---------------------------------------------------------------- commands
def start(now: pd.Timestamp) -> bool:
    state = load_context_state()
    before = dict(state)
    if not state["started"]:
        state["started"] = send_email(
            "✅ [SEW] 새 차단기가 켜졌습니다",
            "이 메일이 보이면 알림 메일이 정상입니다.\n\n"
            "이제 미국 장이 열려 있는 동안 5분마다 확인하고, 이상할 때만 메일을 보냅니다.",
        )
    check_context(state)
    if state != before:
        save_state(CONTEXT_STATE_PATH, state)
        if not publish(CONTEXT_STATE_PATH):
            raise SystemExit("[SEW] credit and positioning state could not be pushed")
    return needs_watch(now) or is_unfinished(now, load_state())


def is_unfinished(now: pd.Timestamp, state: dict) -> bool:
    """True when nobody has closed the books on the latest session yet."""
    return state["closed"] is not None and state["closed"] < str(last_closed_session(now)[0].date())


def finish_session(now: pd.Timestamp, state: dict) -> bool:
    """Count the checks of the latest closed session, and say so if too few."""
    opening, closing = last_closed_session(now)
    session = str(opening.date())
    checks = state["checks"] if state["session"] == session else 0
    possible = int((closing - opening - FIRST_CHECK_DELAY).total_seconds() // CHECK_SECONDS)
    if checks < MIN_COVERAGE * possible and not send_email(
        "⚠️ [SEW] 어젯밤 감시가 충분하지 않았습니다",
        f"미국 장({session}) 동안 {possible}번 확인해야 하는데 {checks}번만 확인했습니다.\n"
        "이날은 메일이 없었더라도 시장이 조용했다고 볼 수 없습니다.",
    ):
        return False
    shock = state["shock_level"] if state["session"] == session else 0
    log_line(now, f"SESSION_END | SEW=WATCH_DONE | session={session} | checks={checks}/{possible} | shock_level={shock}")
    state["closed"] = session
    return True


def check_once(now: pd.Timestamp, state: dict, blind: int) -> tuple[int, bool]:
    """One look at the market. Returns the blind count and whether to publish."""
    try:
        moves = fetch_moves(now)
    except Exception as error:  # Yahoo fails in many ways; BLIND covers them all.
        print(f"[SEW] price download failed ({type(error).__name__}: {error})")
        moves = {}

    summary = " ".join(f"{name}={move['pct']:+.2f}%({move['size']:+.1f})" for name, move in moves.items())
    print(f"[SEW] {now.tz_convert(SEOUL):%m-%d %H:%M KST} {summary or 'no prices'}", flush=True)

    changed = False
    # Fewer than four assets cannot be trusted to show "several at once".
    if len(moves) < 4:
        blind += 1
        if blind >= BLIND_CHECKS and not state["blind_sent"]:
            state["blind_sent"] = send_email(
                "⚠️ [SEW] 시세를 못 받고 있습니다",
                "미국 장이 열려 있는데 30분째 시세가 제대로 들어오지 않습니다. 그동안은 급변을 놓칠 수 있습니다.",
            )
            if state["blind_sent"]:
                log_line(now, "ALERT | SEW=BLIND | no usable prices for 30 minutes | email=YES")
                changed = True
    else:
        blind = 0
        state["checks"] += 1

    # SPY alone is enough for its own two rules.
    changed = check_shock(now, state, moves, summary) or changed
    changed = check_drop(now, state, moves) or changed
    return blind, changed


def check_shock(now: pd.Timestamp, state: dict, moves: dict, summary: str) -> bool:
    level = shock_level(moves)
    if level <= state["shock_level"]:
        return False
    lines = "\n".join(
        f"- {LABELS[name]}: {move['pct']:+.2f}% (평소 하루의 {abs(move['size']):.1f}배)" for name, move in moves.items()
    )
    if group_level(moves) == level:
        event = "CROSS_ASSET_SHOCK"
        title = "매우 큰 시장 충격" if level == 2 else "여러 자산이 동시에 급변"
        rule = (
            "울린 규칙: 동시 급변\n5개 묶음(주식, 공포지수, 회사채, 달러, 유가) 중 "
            f"3개 이상이 평소 하루의 {SHOCK_SIGMA[level]:.0f}배 넘게 움직였습니다."
        )
    else:
        event = "SPY_PLAIN_DROP"
        title = f"미국 주식 하루 {moves['SPY']['pct']:+.1f}%"
        rule = "울린 규칙: 하루 큰 하락\n미국 주식(SPY)이 어제 종가보다 3% 이상 떨어졌습니다."
    if not send_email(
        f"🚨 [SEW 차단기] {title}",
        f"{rule}\n\n{now.tz_convert(SEOUL):%Y-%m-%d %H:%M} (한국시간) 기준, 어제 종가 대비입니다.\n\n{lines}",
    ):
        return False
    state["shock_level"] = level
    log_line(now, f"ALERT | SEW=DEADMAN | EVENT={event} | level={level} | PortfolioAction=NONE | email=YES | {summary}")
    log_event(now, "TRIGGERED", event, f"level={level} {summary}")
    return True


def check_drop(now: pd.Timestamp, state: dict, moves: dict) -> bool:
    from_high = moves.get("SPY", {}).get("from_high")
    if from_high is None:
        return False
    before = state["drop_step"]
    step = drop_step(from_high, before or 0)
    if step == before:
        return False
    # The first look only records where SPY already is, without a mail.
    if before is not None and step > before:
        if not send_email(
            f"⚠️ [SEW 하락] 미국 주식이 고점보다 {from_high:.1f}%",
            f"울린 규칙: 고점 대비 하락\n미국 주식(SPY)이 최근 1년 최고 종가보다 "
            f"{-DROP_STEPS[step - 1]:.0f}% 이상 내려왔습니다. 하루 급락이 아니라 천천히 빠져도 울리는 알림입니다.\n\n"
            f"- 지금: {moves['SPY']['price']:.2f} (고점 대비 {from_high:.1f}%)\n"
            f"- 기준: -5%, -10%, -20%에서 한 번씩. -2% 안으로 회복하면 처음부터 다시 셉니다.",
        ):
            return False
        log_line(now, f"ALERT | SEW=DROP | step={step} | SPY from high={from_high:.1f}% | PortfolioAction=NONE | email=YES")
    state["drop_step"] = step
    return True


def begin_session(now: pd.Timestamp, state: dict, session: str) -> bool:
    """Reset the daily rules. True when yesterday's alarm was cleared."""
    if state["session"] == session:
        return False
    had_shock = state["shock_level"] > 0
    state.update(session=session, shock_level=0, blind_sent=False, checks=0)
    if had_shock:
        # Not at the close, so the morning page still shows the alarm.
        log_event(now, "CLEARED", "NORMAL", "New session, SEW shock alarm cleared")
    return had_shock


def watch(budget_minutes: int, clock=lambda: pd.Timestamp.now(tz="UTC"), sleep=time.sleep) -> None:
    deadline = clock() + pd.Timedelta(minutes=budget_minutes)
    state = load_state()
    if state["closed"] is None:
        # First run ever: older sessions are not ours to judge.
        state["closed"] = str(last_closed_session(clock())[0].date())
    unpublished = False
    if is_unfinished(clock(), state) and finish_session(clock(), state):
        unpublished = not publish_watch(state)

    bounds = session_bounds(clock().tz_convert(NEW_YORK).date())
    if bounds is not None and clock() < bounds[1]:
        opening, closing = bounds
        first_check = opening + FIRST_CHECK_DELAY
        blind = 0
        while clock() < min(deadline, closing):
            if clock() < first_check:
                sleep(min((first_check - clock()).total_seconds(), CHECK_SECONDS))
                continue
            cleared = begin_session(clock(), state, str(opening.date()))
            blind, changed = check_once(clock(), state, blind)
            if cleared or changed or unpublished:
                unpublished = not publish_watch(state)
            sleep(CHECK_SECONDS)
        unpublished = unpublished or clock() >= first_check
        if clock() >= closing:
            finish_session(clock(), state)

    if unpublished and not publish_watch(state):
        raise SystemExit("[SEW] results could not be pushed")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=["start", "watch"])
    parser.add_argument("--budget-minutes", type=int, default=330)
    args = parser.parse_args()
    if args.command == "watch":
        watch(args.budget_minutes)
    else:
        wanted = start(pd.Timestamp.now(tz="UTC"))
        print(f"[SEW] watch needed: {wanted}")
        if os.getenv("GITHUB_OUTPUT"):
            with open(os.environ["GITHUB_OUTPUT"], "a", encoding="utf-8") as handle:
                handle.write(f"watch={'true' if wanted else 'false'}\n")
    if unsent:
        raise SystemExit(f"[SEW] {len(unsent)} email(s) could not be sent")


if __name__ == "__main__":
    main()
