# pages/market_news.py
import streamlit as st
import requests
from config import API_BASE

def show_news():
    st.title("📰 Market News")
    
    if st.button("Fetch Latest News"):
        try:
            response = requests.get(f"{API_BASE}/news/blended", timeout=30)
            if response.status_code == 200:
                data = response.json()
                st.success("News fetched successfully!")
                
                # Display news from different sources
                if "newsapi" in data and "results" in data["newsapi"]:
                    st.subheader("📰 General Financial News")
                    for article in data["newsapi"]["results"][:5]:
                        st.markdown(f"**{article.get('title', 'No title')}**")
                        st.markdown(f"*Source: {article.get('source', 'Unknown')}*")
                        if article.get('description'):
                            st.markdown(article['description'])
                        st.markdown("---")
                
                if "moneycontrol" in data and "results" in data["moneycontrol"]:
                    st.subheader("🇮🇳 Indian Market News")
                    for article in data["moneycontrol"]["results"][:5]:
                        st.markdown(f"**{article.get('title', 'No title')}**")
                        st.markdown(f"*Source: {article.get('source', 'Unknown')}*")
                        st.markdown("---")
            else:
                st.error(f"Failed to fetch news: {response.status_code}")
        except Exception as e:
            st.error(f"Error fetching news: {str(e)}")
    else:
        st.info("Click the button above to fetch the latest financial news.")
