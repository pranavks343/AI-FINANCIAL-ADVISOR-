# unified_app/main.py - Main Streamlit Application
import streamlit as st
import os
import sys
from pathlib import Path

# Add the current directory to Python path
current_dir = Path(__file__).parent
sys.path.append(str(current_dir))

# Import all the page modules
from pages.home import show_home
from pages.portfolio import show_portfolio
from pages.market_news import show_news
from pages.chatbot import show_chatbot
from pages.planning_tools import show_planner
from pages.credit_score import show_credit_score_tool
from pages.knowledge_base import show_knowledge_base
from pages.gov_data import show_gov_data

# Page configuration
st.set_page_config(
    page_title="AI Financial Advisor", 
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        font-weight: bold;
        background: linear-gradient(90deg, #1f77b4, #ff7f0e);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        text-align: center;
        margin-bottom: 2rem;
    }
    .sidebar .sidebar-content {
        background: linear-gradient(180deg, #f8f9fa, #e9ecef);
    }
    .metric-card {
        background: linear-gradient(135deg, #ffffff, #f8f9fa);
        padding: 1.5rem;
        border-radius: 10px;
        box-shadow: 0 4px 6px rgba(0,0,0,0.1);
        margin: 0.5rem 0;
        border-left: 4px solid #1f77b4;
    }
    .success-box {
        background: linear-gradient(135deg, #d4edda, #c3e6cb);
        padding: 1rem;
        border-radius: 8px;
        border-left: 4px solid #28a745;
        margin: 1rem 0;
    }
    .error-box {
        background: linear-gradient(135deg, #f8d7da, #f5c6cb);
        padding: 1rem;
        border-radius: 8px;
        border-left: 4px solid #dc3545;
        margin: 1rem 0;
    }
    .info-box {
        background: linear-gradient(135deg, #d1ecf1, #bee5eb);
        padding: 1rem;
        border-radius: 8px;
        border-left: 4px solid #17a2b8;
        margin: 1rem 0;
    }
    .stButton > button {
        background: linear-gradient(90deg, #1f77b4, #ff7f0e);
        color: white;
        border: none;
        border-radius: 20px;
        padding: 0.5rem 2rem;
        font-weight: bold;
        transition: all 0.3s ease;
    }
    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 4px 8px rgba(0,0,0,0.2);
    }
    
    /* Hide the default Streamlit page navigation that appears at the top */
    .stSidebar .stRadio > div > div:first-child {
        display: none !important;
    }
    
    /* Hide the default page navigation menu */
    .stSidebar [data-testid="stSidebarNav"] {
        display: none !important;
    }
</style>
""", unsafe_allow_html=True)

# Main header
st.markdown('<h1 class="main-header">🤖 AI Financial Advisor</h1>', unsafe_allow_html=True)

# Sidebar navigation
st.sidebar.title("🧭 Navigation")
page = st.sidebar.radio(
    "Go to",
    [
        "🏠 Home", 
        "📊 Portfolio", 
        "📰 Market News", 
        "🤖 AI Chatbot", 
        "📈 Planning Tools", 
        "💳 Credit Score Tips", 
        "📚 Knowledge Base (RAG)", 
        "🏛 Gov Data"
    ]
)

# Page routing
if page == "🏠 Home":
    show_home()
elif page == "📊 Portfolio":
    show_portfolio()
elif page == "📰 Market News":
    show_news()
elif page == "🤖 AI Chatbot":
    show_chatbot()
elif page == "📈 Planning Tools":
    show_planner()
elif page == "💳 Credit Score Tips":
    show_credit_score_tool()
elif page == "📚 Knowledge Base (RAG)":
    show_knowledge_base()
elif page == "🏛 Gov Data":
    show_gov_data()

# Footer
st.sidebar.markdown("---")
st.sidebar.markdown("**AI Financial Advisor**")
st.sidebar.markdown("Powered by OpenAI & Streamlit")
