# frontend/streamlit_app/MarketNews.py
import streamlit as st
from modules.news_fetcher import blended_financial_news

def show_news():
    st.title("📰 Market News (Reuters • Yahoo • Moneycontrol)")
    query = st.text_input("Query", "markets OR nifty OR sensex")
    count = st.slider("Articles", 3, 20, 8)

    if st.button("Fetch"):
        with st.spinner("Fetching latest news..."):
            data = blended_financial_news(query, count)
            
            # NewsAPI
            st.subheader("From NewsAPI")
            newsapi = data.get("newsapi", {})
            
            if "error" in newsapi:
                st.warning(f"NewsAPI: {newsapi['error']}")
            
            for a in (newsapi.get("results") or []):
                st.markdown(f"**{a['title']}**  \n_{a.get('source')}_ — {a.get('publishedAt')}  \n[{a.get('url')}]({a.get('url')})")
                st.write(a.get("description") or "")
                st.write("---")

            # Moneycontrol
            st.subheader("From Moneycontrol")
            mc = data.get("moneycontrol", {})
            
            if "error" in mc:
                st.warning(f"Moneycontrol: {mc['error']}")
            
            for a in (mc.get("results") or []):
                st.markdown(f"**{a['title']}**  \n[{a.get('url')}]({a.get('url')})")
                st.write("---")
