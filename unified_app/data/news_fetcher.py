# data/news_fetcher.py
from typing import List, Dict, Any, Optional
import os
import requests
from bs4 import BeautifulSoup

NEWS_API_KEY = os.getenv("NEWS_API_KEY")


# ---------- NEWSAPI (Reuters/Yahoo Finance coverage via keyword) ----------
def newsapi_search(query: str, count: int = 10, language: str = "en") -> Dict[str, Any]:
    if not NEWS_API_KEY:
        return {"error": "NEWS_API_KEY missing"}
    url = (
        "https://newsapi.org/v2/everything?"
        f"q={requests.utils.quote(query)}&pageSize={count}&language={language}&sortBy=publishedAt&apiKey={NEWS_API_KEY}"
    )
    r = requests.get(url, timeout=20)
    if r.status_code != 200:
        return {"error": f"NewsAPI failed: {r.text}"}
    data = r.json()
    articles = data.get("articles", [])
    # Normalize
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


# ---------- MONEYCONTROL SCRAPER ----------
def moneycontrol_headlines(count: int = 10) -> Dict[str, Any]:
    url = "https://www.moneycontrol.com/news/"
    r = requests.get(url, timeout=20, headers={"User-Agent": "Mozilla/5.0"})
    if r.status_code != 200:
        return {"error": f"Moneycontrol fetch failed: {r.status_code}"}
    soup = BeautifulSoup(r.text, "html.parser")
    # Moneycontrol changes often; keep selector resilient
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


# ---------- COMPOSED ----------
def blended_financial_news(query: str = "markets OR stocks OR nifty OR sensex", count: int = 10) -> Dict[str, Any]:
    """
    Returns NewsAPI hits + Moneycontrol headlines for India flavor.
    """
    out = {"query": query, "count": count}
    out["newsapi"] = newsapi_search(query, count)
    out["moneycontrol"] = moneycontrol_headlines(min(count, 10))
    return out
