# frontend/streamlit_app/Portfolio.py
import streamlit as st
import pandas as pd
from modules.market_data import combined_stock_overview, yf_history

def show_portfolio():
    st.title("📊 Portfolio Analyzer (YFinance + OpenBB)")

    ticker = st.text_input("Ticker (e.g., TCS.NS / INFY.NS / AAPL)", "TCS.NS")
    col1, col2 = st.columns(2)
    with col1:
        period = st.selectbox("History Period", ["1mo", "3mo", "6mo", "1y", "2y", "5y"], index=3)
    with col2:
        interval = st.selectbox("Interval", ["1d", "1wk", "1mo"], index=0)

    if st.button("Get Overview + History"):
        with st.spinner("Fetching stock data..."):
            # Overview (YFinance + OpenBB)
            data = combined_stock_overview(ticker)
            yf = data.get("yfinance", {})
            
            st.subheader("Snapshot (YFinance)")
            colA, colB, colC = st.columns(3)
            colA.metric("Price", f"{yf.get('price')} {yf.get('currency') or ''}")
            colB.metric("P/E", yf.get("pe_ratio"))
            colC.metric("Mkt Cap", yf.get("market_cap"))

            # OpenBB Data (if available)
            openbb_data = data.get("openbb", {})
            if "error" in openbb_data:
                st.caption("OpenBB Status")
                if "not available" in openbb_data["error"]:
                    st.info("📊 OpenBB integration available but not configured")
                else:
                    st.warning(f"⚠️ OpenBB: {openbb_data['error']}")
            elif "note" in openbb_data:
                st.caption("OpenBB Status")
                st.info(f"📊 {openbb_data['note']}")
            else:
                st.caption("OpenBB Additional Data")
                st.json(openbb_data)

            # History (YFinance)
            hist = yf_history(ticker, period, interval)
            
            if "error" in hist:
                st.error(hist["error"])
            else:
                rows = hist.get("rows", [])
                if rows:
                    df = pd.DataFrame(rows)
                    # Expect columns: date, open, high, low, close, adj close, volume
                    if "date" in df.columns:
                        df["date"] = pd.to_datetime(df["date"])
                        df = df.sort_values("date")
                        st.subheader("Price Chart")
                        st.line_chart(df.set_index("date")["close"])
                        st.dataframe(df.tail(10))
                else:
                    st.warning("No history returned.")
