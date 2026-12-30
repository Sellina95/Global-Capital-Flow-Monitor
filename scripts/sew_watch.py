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
import re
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
# Credit spreads come a day or two late, plus weekends and holidays.
DATA_MAX_AGE = pd.Timedelta(days=10)
MIN_COVERAGE = 0.8
# Yahoo needs a few minutes to show the first bar of the day.
FIRST_CHECK_DELAY = pd.Timedelta(minutes=5)
START_WINDOW = pd.Timedelta(hours=8)

# Subjects that could not be sent. The run ends red, so GitHub sends its own mail.
unsent: set[str] = set()
# Files of `start` that could not be pushed. Also ends red, but only after the watch was asked for.
unpushed: list[str] = []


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
    """The known values. Empty when the file is missing or broken: that must not stop the watch."""
    try:
        frame = pd.read_csv(path, usecols=["date", column], dtype=str)
        values = pd.to_numeric(frame[column], errors="coerce").astype(float)
    except Exception as error:
        print(f"[SEW] {path.name} could not be read ({type(error).__name__})")
        return pd.Series(dtype=float)
    values.index = frame["date"].astype(str)
    return values[values.abs() < float("inf")]


def unavailable(now: pd.Timestamp, values: pd.Series, needed: int) -> str:
    """Why these numbers cannot be used, or an empty text when they can."""
    if len(values) < needed:
        return "no usable values"
    latest = pd.to_datetime(str(values.index[-1])[:10], errors="coerce")
    if pd.isna(latest) or now.tz_convert(SEOUL).tz_localize(None) - latest > DATA_MAX_AGE:
        return f"last value is from {values.index[-1]}"
    return ""


def report_missing_data(now: pd.Timestamp, state: dict, missing: dict[str, str]) -> None:
    """Record which data is missing or back. Mail each missing name once a day."""
    today = f"{now.tz_convert(SEOUL):%Y-%m-%d}"
    known = state["context_blind"]
    same_day = known.get("day") == today
    told, before = known.get("told", []) if same_day else [], known.get("missing", [])
    if missing and (set(missing) != set(before) or not same_day):
        log_line(now, f"DATA_UNAVAILABLE | {'; '.join(missing.values())}")
    back = [label for label in before if label not in missing]
    if back:
        log_line(now, f"DATA_RESTORED | {', '.join(re.findall(r'[A-Z0-9_]{3,}', ' '.join(back)))}")
    new = [label for label in missing if label not in told]
    if new:
        subject = f"⚠️ [SEW] 데이터 없음: {', '.join(missing)}"
        # While mail is down, one waiting copy is enough.
        state["pending"] = [mail for mail in state["pending"] if mail[0] != subject]
        queue_mail(
            state, subject,
            "아래 데이터를 쓸 수 없어서 오늘은 확인하지 못했습니다.\n\n"
            + "\n".join(f"- {label}" for label in missing)
            + "\n\n다시 읽힐 때까지 이 데이터의 알림은 울리지 않습니다. 장중 5분 감시는 그대로 합니다.",
        )
    told = [*told, *new]
    state["context_blind"] = {"day": today, "told": told, "missing": list(missing)} if told else {}


def check_context(now: pd.Timestamp, state: dict) -> None:
    """Credit and positioning data only change once a day, with the report."""
    credit = read_column(CREDIT_CSV, "HY_OAS")
    level = credit_level(credit, state["credit_level"])
    if level > state["credit_level"]:
        title = "신용위기 수준" if level == 2 else "신용시장 스트레스"
        queue_mail(
            state,
            f"⚠️ [SEW 신용] {title}: 하이일드 스프레드 {credit.iloc[-1]:.2f}%",
            f"고위험 회사채의 추가 금리(하이일드 스프레드)가 비정상적으로 올랐습니다.\n\n"
            f"- 지금: {credit.iloc[-1]:.2f}% ({credit.index[-1]} 기준)\n"
            f"- 5번 전 발표값: {credit.iloc[-6]:.2f}%\n"
            f"- 기준: 4% 이상에서 상승, 또는 5번 사이 0.5%p 이상 확대, 또는 6% 이상",
        )
    state["credit_level"] = level

    position = read_column(CONTEXT_CSV, "SP500_POS_Z")
    # Both levels stay as they were when their numbers cannot be read.
    missing = {}
    for label, column, path, values, needed in (
        ("신용 (HY_OAS)", "HY_OAS", CREDIT_CSV, credit, 6), ("쏠림 (SP500_POS_Z)", "SP500_POS_Z", CONTEXT_CSV, position, 1),
    ):
        reason = unavailable(now, values, needed)
        if reason:
            missing[label] = f"{column} in {path.name}: {reason}"
    report_missing_data(now, state, missing)
    level = position_level(position, state["position_level"])
    if level > state["position_level"]:
        latest = position.iloc[-1]
        queue_mail(
            state,
            f"⚠️ [SEW 쏠림] S&P500 쏠림 점수 {latest:+.2f}",
            f"S&P500 쏠림 점수(POS_Z)가 평소 범위를 벗어났습니다.\n"
            "이 점수는 실제 투자자 보유량이 아니라 1년치 가격으로 계산한 값입니다.\n\n"
            f"- 지금: {latest:+.2f} ({position.index[-1]} 기준)\n"
            f"- 기준: ±2 초과, 또는 하루 0.5 넘게 빠르게 변화\n"
            f"- 플러스는 지나치게 오른 쪽, 마이너스는 지나치게 내린 쪽입니다.",
        )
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


def queue_mail(state: dict, subject: str, body: str) -> None:
    """An alarm is recorded first. Its mail waits here until it is really sent."""
    state["pending"] = [*state["pending"], [subject, body]]


def send_queued(now: pd.Timestamp, state: dict) -> bool:
    """True when a waiting mail went out."""
    waiting = [mail for mail in state["pending"] if not send_email(*mail)]
    for mail in state["pending"]:
        if mail not in waiting:
            log_line(now, "MAIL_SENT | one SEW mail went out")
    sent = waiting != state["pending"]
    state["pending"] = waiting
    return sent


def read_state(path: Path, state: dict) -> dict:
    """The defaults in `state`, updated with what the file knows about them."""
    if path.exists():
        try:
            saved = json.loads(path.read_text(encoding="utf-8"))
            state.update({
                key: value for key, value in saved.items()
                if key in state and (state[key] is None or isinstance(value, type(state[key])))
            })
        except (ValueError, AttributeError) as error:
            # Starting over may repeat a mail or lose a waiting one. Stopping would end the watch.
            print(f"[SEW] {path.name} could not be read ({type(error).__name__}), starting over")
    return state


def load_state() -> dict:
    return read_state(STATE_PATH, {
        "session": None, "shock_level": 0, "blind_sent": [], "checks": 0, "drop_step": None, "closed": None,
        "pending": [],
    })


def load_context_state() -> dict:
    return read_state(CONTEXT_STATE_PATH, {
        "credit_level": 0, "position_level": 0, "started": False, "context_blind": {}, "pending": [],
    })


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
    check_context(now, state)
    send_queued(now, state)
    if state != before:
        save_state(CONTEXT_STATE_PATH, state)
        if not publish(CONTEXT_STATE_PATH, ALERTS_LOG):
            unpushed.append(CONTEXT_STATE_PATH.name)
    watch_state = load_state()
    return needs_watch(now) or is_unfinished(now, watch_state) or bool(watch_state["pending"])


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


def check_once(now: pd.Timestamp, state: dict, blind: dict[str, int]) -> bool:
    """One look at the market. True when there is something to publish."""
    try:
        moves = fetch_moves(now)
    except Exception as error:  # Yahoo fails in many ways; BLIND covers them all.
        print(f"[SEW] price download failed ({type(error).__name__}: {error})")
        moves = {}

    summary = " ".join(f"{name}={move['pct']:+.2f}%({move['size']:+.1f})" for name, move in moves.items())
    print(f"[SEW] {now.tz_convert(SEOUL):%m-%d %H:%M KST} {summary or 'no prices'}", flush=True)

    changed = check_prices(now, state, moves, blind)
    # Fewer than four assets cannot be trusted to show "several at once".
    if len(moves) >= 4:
        state["checks"] += 1

    # SPY alone is enough for its own two rules.
    changed = check_shock(now, state, moves, summary) or changed
    changed = check_drop(now, state, moves) or changed
    return send_queued(now, state) or changed


def check_prices(now: pd.Timestamp, state: dict, moves: dict, blind: dict[str, int]) -> bool:
    """Record which prices have been missing for 30 minutes. Mail once per asset and session."""
    back = [name for name in moves if blind.get(name, 0) >= BLIND_CHECKS]
    if back:
        log_line(now, f"DATA_RESTORED | prices are back: {', '.join(back)}")
    for name in LABELS:
        blind[name] = 0 if name in moves else blind.get(name, 0) + 1
    gone = [name for name in LABELS if blind[name] >= BLIND_CHECKS]
    new = [name for name in gone if blind[name] == BLIND_CHECKS]
    if new:
        log_line(now, f"DATA_UNAVAILABLE | no usable prices for 30 minutes: {', '.join(new)}")
    if set(new) <= set(state["blind_sent"]):
        return bool(back or new)
    state["blind_sent"] = sorted({*state["blind_sent"], *new})
    queue_mail(
        state,
        f"⚠️ [SEW] 시세 없음: {', '.join(gone)}",
        "미국 장이 열려 있는데 30분째 아래 시세가 들어오지 않습니다.\n\n"
        + "\n".join(f"- {LABELS[name]}" for name in gone)
        + "\n\n그동안은 급변을 놓칠 수 있습니다.",
    )
    return True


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
    state["shock_level"] = level
    log_line(now, f"ALERT | SEW=DEADMAN | EVENT={event} | level={level} | PortfolioAction=NONE | {summary}")
    log_event(now, "TRIGGERED", event, f"level={level} {summary}")
    queue_mail(
        state,
        f"🚨 [SEW 차단기] {title}",
        f"{rule}\n\n{now.tz_convert(SEOUL):%Y-%m-%d %H:%M} (한국시간) 기준, 어제 종가 대비입니다.\n\n{lines}",
    )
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
        log_line(now, f"ALERT | SEW=DROP | step={step} | SPY from high={from_high:.1f}% | PortfolioAction=NONE")
        queue_mail(
            state,
            f"⚠️ [SEW 하락] 미국 주식이 고점보다 {from_high:.1f}%",
            f"울린 규칙: 고점 대비 하락\n미국 주식(SPY)이 최근 1년 최고 종가보다 "
            f"{-DROP_STEPS[step - 1]:.0f}% 이상 내려왔습니다. 하루 급락이 아니라 천천히 빠져도 울리는 알림입니다.\n\n"
            f"- 지금: {moves['SPY']['price']:.2f} (고점 대비 {from_high:.1f}%)\n"
            f"- 기준: -5%, -10%, -20%에서 한 번씩. -2% 안으로 회복하면 처음부터 다시 셉니다.",
        )
    state["drop_step"] = step
    return True


def begin_session(now: pd.Timestamp, state: dict, session: str) -> bool:
    """Reset the daily rules. True when yesterday's alarm was cleared."""
    if state["session"] == session:
        return False
    had_shock = state["shock_level"] > 0
    state.update(session=session, shock_level=0, blind_sent=[], checks=0)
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
    late_mail = send_queued(clock(), state)
    if (is_unfinished(clock(), state) and finish_session(clock(), state)) or late_mail:
        unpublished = not publish_watch(state)

    bounds = session_bounds(clock().tz_convert(NEW_YORK).date())
    if bounds is not None and clock() < bounds[1]:
        opening, closing = bounds
        first_check = opening + FIRST_CHECK_DELAY
        blind: dict[str, int] = {}
        while clock() < min(deadline, closing):
            if clock() < first_check:
                sleep(min((first_check - clock()).total_seconds(), CHECK_SECONDS))
                continue
            cleared = begin_session(clock(), state, str(opening.date()))
            changed = check_once(clock(), state, blind)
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
    if unpushed:
        raise SystemExit(f"[SEW] could not be pushed: {', '.join(unpushed)}")


if __name__ == "__main__":
    main()
