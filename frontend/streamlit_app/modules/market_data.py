# frontend/streamlit_app/modules/market_data.py
from typing import Dict, Any, List
import datetime as dt
import yfinance as yf

# --- OpenBB (optional) ---
try:
    from openbb import obb
    _OPENBB_OK = True
    # Test if OpenBB is properly initialized
    try:
        # Quick test to see if obb is working
        hasattr(obb, 'equity')
    except Exception:
        _OPENBB_OK = False
except Exception:
    _OPENBB_OK = False


def yf_snapshot(ticker: str) -> Dict[str, Any]:
    """Get current stock snapshot from Yahoo Finance"""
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
    """Get historical stock data from Yahoo Finance"""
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


def openbb_summary(ticker: str) -> Dict[str, Any]:
    """Get stock summary from OpenBB (optional)"""
    if not _OPENBB_OK:
        return {"error": "OpenBB not available"}
    try:
        # Try different OpenBB API approaches for compatibility
        try:
            # Method 1: Try newer API without session
            res = obb.equity.profile(symbol=ticker)
        except:
            try:
                # Method 2: Try with different endpoint
                res = obb.equity.fundamental.overview(symbol=ticker)
            except:
                # Method 3: Fallback to basic info
                return {"source": "openbb", "ticker": ticker, "note": "OpenBB data temporarily unavailable"}
        
        # Convert result to dict
        if hasattr(res, "model_dump"):
            summary_data = res.model_dump()
        elif hasattr(res, "to_dict"):
            summary_data = res.to_dict()
        else:
            summary_data = dict(res) if res else {}
            
        return {"source": "openbb", "ticker": ticker, "summary": summary_data}
    except Exception as e:
        return {"error": f"OpenBB summary failed: {e}"}


def combined_stock_overview(ticker: str) -> Dict[str, Any]:
    """Returns a merged view: YFinance snapshot + OpenBB summary if available"""
    out = {"ticker": ticker, "generated_at": dt.datetime.utcnow().isoformat() + "Z"}
    out["yfinance"] = yf_snapshot(ticker)
    out["openbb"] = openbb_summary(ticker) if _OPENBB_OK else {"note": "OpenBB not installed"}
    return out


def multi_ticker_snapshots(tickers: List[str]) -> List[Dict[str, Any]]:
    """Get snapshots for multiple tickers"""
    return [yf_snapshot(t) for t in tickers]

