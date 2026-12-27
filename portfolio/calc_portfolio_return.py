import os
from typing import Dict, List, Tuple, Optional

import pandas as pd
import yfinance as yf


PORTFOLIO_LOG_PATH = "data/paper_portfolio_log.csv"
OUTPUT_PATH = "data/paper_portfolio_performance.csv"

# 편도 5bp(0.05%): 백테스트(scripts/backtest/performance.py)와 같은 기준.
# save_portfolio.py의 COST_PCT_ONE_WAY와 같아야 한다.
COST_PCT_ONE_WAY = 0.05


META_COLS = {
    "date",
    "CASH",
    "cash_weight",
    "Cash",
    "total_exposure",
    "recommended_exposure",
}


def fetch_closes(ticker: str, start: str, end: str) -> Optional[pd.Series]:
    """
    start~end(포함) 일별 종가. 가격이 비어 있는 날은 NaN 그대로 남긴다.
    받지 못하면 None. 실패를 0% 수익률로 바꾸지 않기 위해서다.
    """
    try:
        df = yf.download(
            ticker,
            start=start,
            end=(pd.to_datetime(end) + pd.Timedelta(days=1)).strftime("%Y-%m-%d"),
            interval="1d",
            progress=False,
            auto_adjust=False,
            threads=False,
        )
    except Exception as e:
        print(f"⚠️ Price fetch failed for {ticker}: {e}")
        return None

    if df is None or df.empty or "Close" not in df.columns:
        print(f"⚠️ No close data for {ticker}")
        return None

    close = df["Close"]
    if isinstance(close, pd.DataFrame):
        close = close.iloc[:, 0]

    close = pd.to_numeric(close, errors="coerce")
    close.index = pd.to_datetime(close.index).tz_localize(None).normalize()
    return close[~close.index.duplicated(keep="last")].sort_index()


def drop_open_session(close: pd.Series, now: Optional[pd.Timestamp] = None) -> pd.Series:
    """아직 장이 끝나지 않은 날의 가격은 종가가 아니므로 뺀다."""
    now = now or pd.Timestamp.now(tz="America/New_York")
    last_closed = now.tz_localize(None).normalize()
    if now.hour < 17:  # 16:00 마감 + 1시간 여유 (report_gate.py와 동일)
        last_closed -= pd.Timedelta(days=1)
    return close[close.index <= last_closed]


def find_missing_dates(
    market_dates: List[str],
    portfolio_path: str = PORTFOLIO_LOG_PATH,
    output_path: str = OUTPUT_PATH,
) -> List[str]:
    """비중 기록은 있는데 수익률 기록이 없는 거래일."""
    if not os.path.exists(portfolio_path):
        return []

    def dates_in(path: str) -> set:
        dates = pd.to_datetime(pd.read_csv(path, usecols=["date"])["date"], errors="coerce")
        return set(dates.dropna().dt.strftime("%Y-%m-%d"))

    recorded = dates_in(output_path) if os.path.exists(output_path) else set()
    return sorted((dates_in(portfolio_path) & set(market_dates)) - recorded)


def load_portfolio_for_date(
    portfolio_date: str,
    filepath: str = PORTFOLIO_LOG_PATH,
) -> Optional[pd.Series]:
    """
    paper_portfolio_log.csv에서 특정 날짜의 포트폴리오 row를 가져온다.
    performance는 이 날짜의 전략 성과를 채점한다.
    """
    if not os.path.exists(filepath):
        print(f"❌ Portfolio log not found: {filepath}")
        return None

    try:
        df = pd.read_csv(filepath)
    except Exception as e:
        print(f"❌ Failed to read portfolio log: {e}")
        return None

    if df.empty or "date" not in df.columns:
        print("❌ Portfolio log empty or date column missing")
        return None

    df["date"] = pd.to_datetime(df["date"], errors="coerce")
    df = df.dropna(subset=["date"]).sort_values("date").reset_index(drop=True)
    df["date_str"] = df["date"].dt.strftime("%Y-%m-%d")

    exact = df[df["date_str"] == portfolio_date].copy()

    if exact.empty:
        print(f"❌ No portfolio row found for performance date: {portfolio_date}")
        return None

    return exact.iloc[-1]


def extract_ticker_weights(portfolio_row: pd.Series) -> Tuple[Dict[str, float], float]:
    ticker_weights: Dict[str, float] = {}

    for col, val in portfolio_row.items():
        if col in META_COLS or col == "date_str":
            continue

        if pd.isna(val):
            continue

        try:
            weight = float(val)
        except Exception:
            continue

        if weight > 0:
            ticker_weights[col] = weight

    cash_raw = (
        portfolio_row.get("CASH", None)
        if "CASH" in portfolio_row.index
        else portfolio_row.get("cash_weight", 0.0)
    )

    try:
        cash_weight = float(0.0 if pd.isna(cash_raw) else cash_raw)
    except Exception:
        cash_weight = 0.0

    return ticker_weights, cash_weight


def return_for_date(
    close: Optional[pd.Series],
    target_date: str,
    market_index: pd.DatetimeIndex,
) -> Optional[float]:
    """
    target_date 기준 1D 수익률 계산.
    예: target_date=2026-05-07
    → 2026-05-06 close 대비 2026-05-07 close 수익률.

    당일이나 직전 거래일 종가가 없으면 0이 아니라 None을 돌려준다.
    """
    target = pd.to_datetime(target_date).normalize()
    earlier = market_index[market_index < target]
    if close is None or len(earlier) == 0:
        return None

    prev_close = close.get(earlier[-1])
    today_close = close.get(target)

    if pd.isna(prev_close) or pd.isna(today_close) or prev_close == 0:
        return None

    return round(((float(today_close) - float(prev_close)) / float(prev_close)) * 100.0, 4)


def calculate_portfolio_return(
    ticker_weights: Dict[str, float],
    cash_weight: float,
    ticker_returns: Dict[str, float],
) -> Dict[str, float]:
    weighted_contribs: Dict[str, float] = {}
    portfolio_return = 0.0

    for ticker, weight in ticker_weights.items():
        contrib = round((weight / 100.0) * ticker_returns[ticker], 4)
        weighted_contribs[ticker] = contrib
        portfolio_return += contrib

    weighted_contribs["CASH"] = 0.0

    return {
        "portfolio_return_pct": round(portfolio_return, 4),
        "cash_weight": round(cash_weight, 2),
        "ticker_returns": ticker_returns,
        "weighted_contribs": weighted_contribs,
    }


def trade_cost_for_date(
    portfolio_date: str,
    trading_dates: List[str],
    filepath: str = PORTFOLIO_LOG_PATH,
) -> float:
    """
    직전 거래일 비중과 비교해 실제로 바뀐 만큼만 비용을 매긴다.

    주말과 휴장일에는 거래할 수 없으므로, 그사이 바뀐 비중은
    다음 거래일에 한 번 거래한 것으로 본다.
    """
    if portfolio_date not in trading_dates:
        return 0.0

    df = pd.read_csv(filepath)
    df["date"] = pd.to_datetime(df["date"], errors="coerce").dt.strftime("%Y-%m-%d")
    df = df[df["date"].isin(trading_dates)].drop_duplicates("date", keep="last").set_index("date")
    weights = df.drop(columns=[c for c in df.columns if c in META_COLS]).fillna(0.0).sort_index()

    if portfolio_date not in weights.index:
        return 0.0

    pos = weights.index.get_loc(portfolio_date)
    previous = weights.iloc[pos - 1] if pos > 0 else 0.0
    turnover = (weights.iloc[pos] - previous).abs().sum()

    return round(float(turnover) * COST_PCT_ONE_WAY / 100.0, 4)


def save_performance_row(
    portfolio_date: str,
    ticker_weights: Dict[str, float],
    result: Dict[str, float],
    benchmark_return: float,
    trade_cost_impact: float,
    net_portfolio_return: float,
    net_alpha_vs_spy: float,
    output_path: str = OUTPUT_PATH,
) -> None:
    row = {
        "date": portfolio_date,
        "portfolio_return_pct": result["portfolio_return_pct"],
        "benchmark_return_pct": benchmark_return,
        "alpha_vs_spy_pct": round(result["portfolio_return_pct"] - benchmark_return, 4),
        "cash_weight": result["cash_weight"],
        "trade_cost_impact_pct": trade_cost_impact,
        "net_portfolio_return_pct": net_portfolio_return,
        "net_alpha_vs_spy_pct": net_alpha_vs_spy,
        "contrib_CASH": 0.0,
    }

    for ticker, weight in ticker_weights.items():
        row[f"w_{ticker}"] = round(weight, 2)

    for ticker, ret in result["ticker_returns"].items():
        row[f"r_{ticker}"] = round(ret, 4)

    for ticker, contrib in result["weighted_contribs"].items():
        row[f"contrib_{ticker}"] = round(contrib, 4)

    new_df = pd.DataFrame([row])

    if os.path.exists(output_path):
        try:
            old_df = pd.read_csv(output_path)
        except Exception:
            old_df = pd.DataFrame()

        if not old_df.empty and "date" in old_df.columns:
            old_df["date"] = old_df["date"].astype(str)
            old_df = old_df[old_df["date"] != portfolio_date].copy()

        out_df = pd.concat([old_df, new_df], ignore_index=True)
    else:
        out_df = new_df

    if "date" in out_df.columns:
        out_df["date"] = pd.to_datetime(out_df["date"], errors="coerce")
        out_df = out_df.dropna(subset=["date"]).sort_values("date").reset_index(drop=True)
        out_df["date"] = out_df["date"].dt.strftime("%Y-%m-%d")

    os.makedirs("data", exist_ok=True)
    out_df.to_csv(output_path, index=False)

    print(f"✅ Performance saved/updated for action date: {portfolio_date}")
    print(f"✅ File path: {output_path}")


def print_summary(
    portfolio_date: str,
    result: Dict[str, float],
    benchmark_return: float,
    trade_cost_impact: float,
    net_portfolio_return: float,
    net_alpha_vs_spy: float,
) -> None:
    print("")
    print("=== Portfolio Return Summary ===")
    print(f"Action / Performance Date: {portfolio_date}")
    print(f"Portfolio 1D Return: {result['portfolio_return_pct']:.4f}%")
    print(f"SPY 1D Return: {benchmark_return:.4f}%")
    print(f"Alpha vs SPY: {result['portfolio_return_pct'] - benchmark_return:.4f}%")
    print(f"Trade Cost Impact: -{trade_cost_impact:.4f}%")
    print(f"Net Portfolio Return: {net_portfolio_return:.4f}%")
    print(f"Net Alpha vs SPY: {net_alpha_vs_spy:.4f}%")
    print("")


def record_date(portfolio_date: str, closes: Dict[str, Optional[pd.Series]], start: str, end: str) -> bool:
    """하루치 수익률을 계산해 저장한다. 가격이 하나라도 없으면 저장하지 않는다."""
    portfolio_row = load_portfolio_for_date(portfolio_date)

    if portfolio_row is None:
        return False

    ticker_weights, cash_weight = extract_ticker_weights(portfolio_row)

    print(f"📌 Performance target date: {portfolio_date}")
    print(f"📌 Cash weight: {cash_weight:.2f}%")

    if not ticker_weights and cash_weight < 99.0:
        print("⚠️ No ETF weights found and cash is not 100%")
        print(f"cash_weight={cash_weight:.2f}%")
        return False

    if not ticker_weights:
        print("🛡️ CASH-ONLY / DEADMAN portfolio detected")
        print("📌 ETF weights: none")
    else:
        print(f"📌 ETF weights: {ticker_weights}")

    market_index = closes["SPY"].index
    returns = {}
    for ticker in [*ticker_weights, "SPY"]:
        if ticker not in closes:
            closes[ticker] = fetch_closes(ticker, start, end)
        returns[ticker] = return_for_date(closes[ticker], portfolio_date, market_index)

    unavailable = [ticker for ticker, ret in returns.items() if ret is None]
    if unavailable:
        print(f"⚠️ {portfolio_date} not recorded, no price for {unavailable}. The next run tries again.")
        return False

    benchmark_return = returns["SPY"]
    result = calculate_portfolio_return(
        ticker_weights=ticker_weights,
        cash_weight=cash_weight,
        ticker_returns={ticker: returns[ticker] for ticker in ticker_weights},
    )
    trade_cost_impact = trade_cost_for_date(
        portfolio_date, list(market_index.strftime("%Y-%m-%d"))
    )

    net_portfolio_return = round(result["portfolio_return_pct"] - trade_cost_impact, 4)
    net_alpha_vs_spy = round(net_portfolio_return - benchmark_return, 4)

    print_summary(
        portfolio_date=portfolio_date,
        result=result,
        benchmark_return=benchmark_return,
        trade_cost_impact=trade_cost_impact,
        net_portfolio_return=net_portfolio_return,
        net_alpha_vs_spy=net_alpha_vs_spy,
    )

    if ticker_weights:
        print("=== ETF Returns ===")
        for ticker, ret in result["ticker_returns"].items():
            print(f"{ticker}: {ret:.4f}%")

        print("")
        print("=== Weighted Contributions ===")
        for ticker, contrib in result["weighted_contribs"].items():
            print(f"{ticker}: {contrib:.4f}%")

    save_performance_row(
        portfolio_date=portfolio_date,
        ticker_weights=ticker_weights,
        result=result,
        benchmark_return=benchmark_return,
        trade_cost_impact=trade_cost_impact,
        net_portfolio_return=net_portfolio_return,
        net_alpha_vs_spy=net_alpha_vs_spy,
    )
    return True


def main() -> None:
    if not os.path.exists(PORTFOLIO_LOG_PATH):
        print(f"❌ Portfolio log not found: {PORTFOLIO_LOG_PATH}")
        return

    # 직전 종가까지 필요하므로 첫 비중 기록보다 15일 앞에서 시작한다.
    first_date = pd.to_datetime(pd.read_csv(PORTFOLIO_LOG_PATH)["date"], errors="coerce").min()
    start = (first_date - pd.Timedelta(days=15)).strftime("%Y-%m-%d")
    end = pd.Timestamp.now(tz="America/New_York").strftime("%Y-%m-%d")

    spy = fetch_closes("SPY", start, end)
    spy = None if spy is None else drop_open_session(spy)

    if spy is None or spy.dropna().empty:
        print("❌ Could not determine latest completed market date")
        return

    latest_date = spy.dropna().index[-1].strftime("%Y-%m-%d")
    missing = find_missing_dates(list(spy.index.strftime("%Y-%m-%d")))
    print(f"📌 Latest completed market date: {latest_date}")
    print(f"📌 Trading days without a return: {missing or 'none'}")

    closes: Dict[str, Optional[pd.Series]] = {"SPY": spy}
    for portfolio_date in sorted({*missing, latest_date}):
        record_date(portfolio_date, closes, start, end)


if __name__ == "__main__":
    main()
