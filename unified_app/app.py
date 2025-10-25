# unified_app/app.py - Main FastAPI Application
from fastapi import FastAPI, UploadFile, File, Form
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Optional
import tempfile
import os
import shutil

# Import data modules
from data.market_data import combined_stock_overview, yf_history
from data.news_fetcher import blended_financial_news
from data.gov_data_loader import extract_tables_from_pdf, tables_to_records, process_gov_pdf

# Import LLM modules
from llm.rag_qa import build_or_update_index, list_indexes, query_index

app = FastAPI(title="AI Financial Advisor API")

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Pydantic models
class StockReq(BaseModel):
    ticker: str
    period: str = "1y"
    interval: str = "1d"

class NewsReq(BaseModel):
    query: str = "markets OR nifty OR sensex"
    count: int = 10

class RAGBuildReq(BaseModel):
    index_name: str
    file_paths: List[str]

class RAGQueryReq(BaseModel):
    index_name: str
    question: str
    model: Optional[str] = "gpt-4o-mini"

# API Routes
@app.get("/")
def root():
    return {"ok": True, "message": "AI Financial Advisor API running"}

# Stock/ETF endpoints
@app.get("/stocks/overview/{ticker}")
def stocks_overview(ticker: str):
    return combined_stock_overview(ticker)

@app.post("/stocks/history")
def stocks_history(req: StockReq):
    return yf_history(req.ticker, req.period, req.interval)

# News endpoints
@app.get("/news/blended")
def news_blended(query: str = "markets OR nifty OR sensex", count: int = 10):
    return blended_financial_news(query, count)

# RAG endpoints
@app.post("/rag/build")
def rag_build(req: RAGBuildReq):
    msg = build_or_update_index(req.index_name, req.file_paths)
    return {"message": msg, "available_indexes": list_indexes()}

@app.get("/rag/indexes")
def rag_list():
    return {"indexes": list_indexes()}

@app.post("/rag/query")
def rag_query(req: RAGQueryReq):
    ans = query_index(req.index_name, req.question, req.model)
    return {"answer": ans}

@app.post("/rag/upload_and_build")
async def rag_upload_and_build(index_name: str = Form(...), files: List[UploadFile] = File(...)):
    """Upload files and build/update FAISS index."""
    tmpdir = tempfile.mkdtemp()
    try:
        saved_paths = []
        for f in files:
            suffix = os.path.splitext(f.filename)[1]
            dst = os.path.join(tmpdir, f"up_{len(saved_paths)}{suffix}")
            with open(dst, "wb") as out:
                out.write(await f.read())
            saved_paths.append(dst)

        msg = build_or_update_index(index_name, saved_paths)
        return {"message": msg, "index_name": index_name, "available_indexes": list_indexes()}
    finally:
        shutil.rmtree(tmpdir, ignore_errors=True)

# Government data endpoints
@app.post("/gov/tables/upload")
def gov_tables_upload(file: UploadFile = File(...)):
    """Upload a PDF and extract tables as JSON."""
    with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp:
        tmp.write(file.file.read())
        tmp_path = tmp.name
    try:
        tables = extract_tables_from_pdf(tmp_path)
        return tables_to_records(tables, limit=3)
    finally:
        os.remove(tmp_path)

@app.post("/gov/pdf/analyze")
def gov_pdf_analyze(file: UploadFile = File(...)):
    """Upload a PDF and get complete analysis including summary and tables."""
    with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp:
        tmp.write(file.file.read())
        tmp_path = tmp.name
    try:
        result = process_gov_pdf(tmp_path)
        return result
    finally:
        os.remove(tmp_path)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
