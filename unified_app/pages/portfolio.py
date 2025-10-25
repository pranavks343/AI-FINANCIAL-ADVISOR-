# pages/portfolio.py
import streamlit as st
import requests
import pandas as pd
from config import API_BASE
import plotly.graph_objects as go
import plotly.express as px

def get_stock_data(ticker):
    """Get stock data from backend API"""
    try:
        response = requests.get(f"{API_BASE}/stocks/overview/{ticker}", timeout=10)
        if response.status_code == 200:
            return response.json()
        return None
    except:
        return None

def get_stock_history(ticker, period="1y"):
    """Get stock history from backend API"""
    try:
        response = requests.post(
            f"{API_BASE}/stocks/history",
            json={"ticker": ticker, "period": period, "interval": "1d"},
            timeout=10
        )
        if response.status_code == 200:
            return response.json()
        return None
    except:
        return None

def show_portfolio():
    st.title("📊 Portfolio Tracker")
    st.markdown("Track your investments and analyze market performance")
    
    # Check backend status
    try:
        response = requests.get(f"{API_BASE}/", timeout=5)
        if response.status_code != 200:
            st.error("❌ Backend API is not running. Please start the backend server.")
            return
    except:
        st.error("❌ Cannot connect to backend API. Please start the backend server.")
        return
    
    # Portfolio input section
    st.markdown("### 📈 Stock Analysis")
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        ticker = st.text_input(
            "Enter Stock Symbol (e.g., AAPL, MSFT, GOOGL):",
            value="AAPL",
            placeholder="Enter a stock ticker symbol"
        ).upper()
    
    with col2:
        period = st.selectbox(
            "Time Period:",
            ["1mo", "3mo", "6mo", "1y", "2y", "5y"],
            index=3
        )
    
    if st.button("🔍 Analyze Stock", type="primary"):
        if ticker:
            with st.spinner(f"Fetching data for {ticker}..."):
                # Get stock overview
                overview_data = get_stock_data(ticker)
                history_data = get_stock_history(ticker, period)
                
                if overview_data and "yfinance" in overview_data:
                    yf_data = overview_data["yfinance"]
                    
                    # Display key metrics
                    st.markdown("### 📊 Key Metrics")
                    
                    col1, col2, col3, col4 = st.columns(4)
                    
                    with col1:
                        st.metric(
                            "Current Price",
                            f"${yf_data.get('price', 'N/A')}",
                            delta=None
                        )
                    
                    with col2:
                        st.metric(
                            "PE Ratio",
                            f"{yf_data.get('pe_ratio', 'N/A')}",
                            delta=None
                        )
                    
                    with col3:
                        market_cap = yf_data.get('market_cap')
                        if market_cap:
                            if market_cap > 1e12:
                                cap_display = f"${market_cap/1e12:.2f}T"
                            elif market_cap > 1e9:
                                cap_display = f"${market_cap/1e9:.2f}B"
                            else:
                                cap_display = f"${market_cap/1e6:.2f}M"
                        else:
                            cap_display = "N/A"
                        st.metric("Market Cap", cap_display)
                    
                    with col4:
                        st.metric(
                            "Dividend Yield",
                            f"{yf_data.get('dividend_yield', 0)*100:.2f}%" if yf_data.get('dividend_yield') else "N/A"
                        )
                    
                    # Display company info
                    if yf_data.get('long_name'):
                        st.markdown(f"**Company:** {yf_data['long_name']}")
                    
                    # Price chart
                    if history_data and "rows" in history_data:
                        st.markdown("### 📈 Price Chart")
                        
                        df = pd.DataFrame(history_data["rows"])
                        if not df.empty and 'date' in df.columns:
                            df['date'] = pd.to_datetime(df['date'])
                            
                            # Create candlestick chart
                            fig = go.Figure(data=go.Candlestick(
                                x=df['date'],
                                open=df['open'],
                                high=df['high'],
                                low=df['low'],
                                close=df['close'],
                                name=ticker
                            ))
                            
                            fig.update_layout(
                                title=f"{ticker} Stock Price ({period})",
                                xaxis_title="Date",
                                yaxis_title="Price ($)",
                                height=500,
                                showlegend=False
                            )
                            
                            st.plotly_chart(fig, use_container_width=True)
                            
                            # Volume chart
                            if 'volume' in df.columns:
                                st.markdown("### 📊 Trading Volume")
                                fig_volume = px.bar(
                                    df, 
                                    x='date', 
                                    y='volume',
                                    title=f"{ticker} Trading Volume"
                                )
                                fig_volume.update_layout(height=300)
                                st.plotly_chart(fig_volume, use_container_width=True)
                        else:
                            st.warning("No historical data available for the selected period.")
                    else:
                        st.warning("No historical data available.")
                else:
                    st.error(f"❌ Could not fetch data for {ticker}. Please check the ticker symbol.")
        else:
            st.warning("Please enter a stock symbol.")
    
    # Portfolio simulation section
    st.markdown("### 💼 Portfolio Simulation")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("#### Add to Portfolio")
        portfolio_ticker = st.text_input("Stock Symbol:", placeholder="AAPL")
        shares = st.number_input("Number of Shares:", min_value=0.0, value=10.0, step=1.0)
        purchase_price = st.number_input("Purchase Price ($):", min_value=0.0, value=150.0, step=0.01)
        
        if st.button("➕ Add to Portfolio"):
            if portfolio_ticker and shares > 0 and purchase_price > 0:
                # Initialize portfolio in session state
                if "portfolio" not in st.session_state:
                    st.session_state.portfolio = []
                
                # Add stock to portfolio
                st.session_state.portfolio.append({
                    "ticker": portfolio_ticker.upper(),
                    "shares": shares,
                    "purchase_price": purchase_price,
                    "total_cost": shares * purchase_price
                })
                st.success(f"✅ Added {shares} shares of {portfolio_ticker.upper()} to portfolio")
    
    with col2:
        st.markdown("#### Portfolio Summary")
        
        if "portfolio" in st.session_state and st.session_state.portfolio:
            total_investment = sum(stock["total_cost"] for stock in st.session_state.portfolio)
            st.metric("Total Investment", f"${total_investment:,.2f}")
            st.metric("Number of Holdings", len(st.session_state.portfolio))
            
            # Display portfolio table
            portfolio_df = pd.DataFrame(st.session_state.portfolio)
            st.dataframe(portfolio_df, use_container_width=True)
            
            if st.button("🗑️ Clear Portfolio"):
                st.session_state.portfolio = []
                st.rerun()
        else:
            st.info("No stocks in portfolio yet. Add some stocks to get started!")
    
    # Market insights
    st.markdown("### 💡 Market Insights")
    st.markdown("""
    <div class="info-box">
        <h4>Portfolio Management Tips:</h4>
        <ul>
            <li><strong>Diversification</strong> - Don't put all your eggs in one basket</li>
            <li><strong>Regular Review</strong> - Check your portfolio performance monthly</li>
            <li><strong>Risk Management</strong> - Consider your risk tolerance</li>
            <li><strong>Long-term Focus</strong> - Think long-term for better returns</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)
