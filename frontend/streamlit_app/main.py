

# frontend/streamlit_app/main.py
import streamlit as st
from Home import show_home
from Portfolio import show_portfolio
from MarketNews import show_news
from Chatbot import show_chatbot
from PlanningTools import show_planner
from CreditScoreTips import show_credit_score_tool
from KnowledgeBase import show_knowledge_base
from GovData import show_gov_data


st.set_page_config(page_title="AI Financial Advisor", layout="wide")

st.sidebar.title("🧭 Navigation")
page = st.sidebar.radio(
    "Go to",
    ["🏠 Home", "📊 Portfolio", "📰 Market News", "🤖 AI Chatbot", "📈 Planning Tools", "💳 Credit Score Tips", "📚 Knowledge Base (RAG)", "🏛 Gov Data"]
)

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
