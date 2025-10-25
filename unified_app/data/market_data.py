# data/market_data.py
from typing import Dict, Any, List, Optional
import datetime as dt

# --- Yahoo/YFinance ---
import yfinance as yf

# --- OpenBB (optional) ---
try:
    from openbb import obb  # OpenBB SDK (v4+)
    _OPENBB_OK = True
except Exception:
    _OPENBB_OK = False


# ---------- YFINANCE ----------
def yf_snapshot(ticker: str) -> Dict[str, Any]:
    t = yf.Ticker(ticker)
    info = t.info or {}
    price = info.get("regularMarketPrice")
    currency = info.get("currency")
    long_name = info.get("longName") or info.get("shortName")
    return {
        "source": "yfinance",
        "ticker": ticker,
        "long_name": long_name,
        "price": price,
        "currency": currency,
        "pe_ratio": info.get("trailingPE"),
        "market_cap": info.get("marketCap"),
        "dividend_yield": info.get("dividendYield"),
    }


def yf_history(ticker: str, period: str = "1y", interval: str = "1d"):
    df = yf.download(ticker, period=period, interval=interval, progress=False)
    if df is None or df.empty:
        return {"error": f"No history for {ticker}"}
    df = df.reset_index().rename(columns=str.lower)
    return {
        "source": "yfinance",
        "ticker": ticker,
        "period": period,
        "interval": interval,
        "rows": df.to_dict(orient="records"),
    }


# ---------- OPENBB (optional) ----------
def openbb_summary(ticker: str) -> Dict[str, Any]:
    if not _OPENBB_OK:
        return {"error": "OpenBB not available"}
    try:
        # Start once per process; if already started it's a no-op.
        obb.session.start()
        res = obb.stocks.summary(ticker)
        # res is a Pydantic model / dict-like; normalize to dict
        return {"source": "openbb", "ticker": ticker, "summary": res.model_dump() if hasattr(res, "model_dump") else dict(res)}
    except Exception as e:
        return {"error": f"OpenBB summary failed: {e}"}


def openbb_fundamentals(ticker: str) -> Dict[str, Any]:
    if not _OPENBB_OK:
        return {"error": "OpenBB not available"}
    try:
        obb.session.start()
        fundamentals = obb.stocks.fundamentals(ticker)
        return {
            "source": "openbb",
            "ticker": ticker,
            "fundamentals": fundamentals.model_dump() if hasattr(fundamentals, "model_dump") else dict(fundamentals)
        }
    except Exception as e:
        return {"error": f"OpenBB fundamentals failed: {e}"}


# ---------- COMPOSED HELPERS ----------
def combined_stock_overview(ticker: str) -> Dict[str, Any]:
    """
    Returns a merged view: YFinance snapshot + OpenBB summary if available.
    """
    out = {"ticker": ticker, "generated_at": dt.datetime.utcnow().isoformat() + "Z"}
    out["yfinance"] = yf_snapshot(ticker)
    out["openbb"] = openbb_summary(ticker) if _OPENBB_OK else {"note": "OpenBB not installed"}
    return out


def multi_ticker_snapshots(tickers: List[str]) -> List[Dict[str, Any]]:
    return [yf_snapshot(t) for t in tickers]
