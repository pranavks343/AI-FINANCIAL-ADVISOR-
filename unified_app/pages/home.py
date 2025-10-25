# pages/home.py
import streamlit as st
import requests
from config import API_BASE
import time

def check_backend_status():
    """Check if backend API is running"""
    try:
        response = requests.get(f"{API_BASE}/", timeout=5)
        return response.status_code == 200
    except:
        return False

def show_home():
    st.title("💼 AI Financial Advisor")
    st.subheader("Welcome to your personalized financial assistant")
    
    # Backend status indicator
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        if check_backend_status():
            st.markdown('<div class="success-box">✅ Backend API is running</div>', unsafe_allow_html=True)
        else:
            st.markdown('<div class="error-box">❌ Backend API is not running. Some features may not work.</div>', unsafe_allow_html=True)
    
    # Feature overview with enhanced styling
    st.markdown("### 🚀 Key Features")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        <div class="metric-card">
            <h4>📈 Portfolio Tracking</h4>
            <p>Real-time stock tracking and portfolio analysis with advanced metrics</p>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("""
        <div class="metric-card">
            <h4>🤖 AI Chatbot</h4>
            <p>Get instant financial advice powered by GPT-4 with Indian market focus</p>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("""
        <div class="metric-card">
            <h4>📰 Market News</h4>
            <p>Stay updated with latest financial news and market sentiment analysis</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div class="metric-card">
            <h4>📊 Planning Tools</h4>
            <p>Comprehensive SIP, retirement, and goal-based investment planning</p>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("""
        <div class="metric-card">
            <h4>💳 Credit Score</h4>
            <p>Learn strategies to improve your credit score and financial health</p>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("""
        <div class="metric-card">
            <h4>📚 Knowledge Base</h4>
            <p>Upload documents and ask questions using AI-powered RAG system</p>
        </div>
        """, unsafe_allow_html=True)
    
    # Quick actions
    st.markdown("### ⚡ Quick Actions")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        if st.button("🤖 Ask AI Advisor", use_container_width=True):
            st.session_state.page = "🤖 AI Chatbot"
            st.rerun()
    
    with col2:
        if st.button("📰 Latest News", use_container_width=True):
            st.session_state.page = "📰 Market News"
            st.rerun()
    
    with col3:
        if st.button("📊 Portfolio", use_container_width=True):
            st.session_state.page = "📊 Portfolio"
            st.rerun()
    
    # Market overview (if backend is running)
    if check_backend_status():
        st.markdown("### 📊 Market Overview")
        
        if st.button("🔄 Refresh Market Data"):
            with st.spinner("Fetching market data..."):
                try:
                    # Get some sample stock data
                    response = requests.get(f"{API_BASE}/stocks/overview/AAPL", timeout=10)
                    if response.status_code == 200:
                        data = response.json()
                        if "yfinance" in data:
                            yf_data = data["yfinance"]
                            col1, col2, col3, col4 = st.columns(4)
                            
                            with col1:
                                st.metric("Sample Stock", "AAPL", yf_data.get("price", "N/A"))
                            with col2:
                                st.metric("PE Ratio", yf_data.get("pe_ratio", "N/A"))
                            with col3:
                                st.metric("Market Cap", f"${yf_data.get('market_cap', 0):,}" if yf_data.get('market_cap') else "N/A")
                            with col4:
                                st.metric("Currency", yf_data.get("currency", "USD"))
                except Exception as e:
                    st.error(f"Error fetching market data: {str(e)}")
    

if __name__ == "__main__":
    show_home()
