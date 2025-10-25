# frontend/streamlit_app/modules/news_fetcher.py
from typing import Dict, Any
import os
import sys
from pathlib import Path
import requests
from bs4 import BeautifulSoup

# Add parent directory to path to import config
sys.path.insert(0, str(Path(__file__).parent.parent))
from config import NEWS_API_KEY


def newsapi_search(query: str, count: int = 10, language: str = "en") -> Dict[str, Any]:
    """Fetch news from NewsAPI"""
    if not NEWS_API_KEY:
        return {"error": "NEWS_API_KEY missing", "results": []}
    
    url = (
        "https://newsapi.org/v2/everything?"
        f"q={requests.utils.quote(query)}&pageSize={count}&language={language}&sortBy=publishedAt&apiKey={NEWS_API_KEY}"
    )
    
    try:
        r = requests.get(url, timeout=20)
        if r.status_code != 200:
            return {"error": f"NewsAPI failed: {r.text}", "results": []}
        
        data = r.json()
        articles = data.get("articles", [])
        
        items = []
        for a in articles:
            items.append({
                "title": a.get("title"),
                "source": a.get("source", {}).get("name"),
                "url": a.get("url"),
                "publishedAt": a.get("publishedAt"),
                "description": a.get("description"),
            })
        return {"source": "newsapi", "query": query, "results": items}
    except Exception as e:
        return {"error": f"NewsAPI error: {str(e)}", "results": []}


def moneycontrol_headlines(count: int = 10) -> Dict[str, Any]:
    """Scrape headlines from Moneycontrol"""
    url = "https://www.moneycontrol.com/news/"
    
    try:
        r = requests.get(url, timeout=20, headers={"User-Agent": "Mozilla/5.0"})
        if r.status_code != 200:
            return {"error": f"Moneycontrol fetch failed: {r.status_code}", "results": []}
        
        soup = BeautifulSoup(r.text, "html.parser")
        cards = soup.select("li.clearfix, li.premium_news, li.lh_24") or soup.select("article")
        
        results = []
        for c in cards:
            a = c.find("a")
            if not a or not a.get("href"):
                continue
            title = (a.get("title") or a.text or "").strip()
            link = a["href"]
            if title:
                results.append({"title": title, "source": "Moneycontrol", "url": link})
            if len(results) >= count:
                break
        
        return {"source": "moneycontrol", "results": results}
    except Exception as e:
        return {"error": f"Moneycontrol error: {str(e)}", "results": []}


def blended_financial_news(query: str = "markets OR stocks OR nifty OR sensex", count: int = 10) -> Dict[str, Any]:
    """Returns NewsAPI hits + Moneycontrol headlines for India flavor"""
    out = {"query": query, "count": count}
    out["newsapi"] = newsapi_search(query, count)
    out["moneycontrol"] = moneycontrol_headlines(min(count, 10))
    return out

