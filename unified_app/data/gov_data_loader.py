# data/gov_data_loader.py
from typing import List, Dict, Any
import pandas as pd
import tabula  # requires Java in PATH
import fitz  # PyMuPDF for text extraction
import os
from openai import OpenAI

def extract_tables_from_pdf(file_path: str) -> List[pd.DataFrame]:
    """
    Extracts tables from a PDF (RBI Bulletins, SEBI reports, Budget docs).
    """
    tables = tabula.read_pdf(file_path, pages="all", multiple_tables=True)
    return tables or []


def extract_text_from_pdf(file_path: str) -> str:
    """
    Extracts text content from a PDF file.
    """
    try:
        doc = fitz.open(file_path)
        text_content = ""
        
        for page_num in range(doc.page_count):
            page = doc.load_page(page_num)
            text_content += page.get_text()
        
        doc.close()
        return text_content
    except Exception as e:
        return f"Error extracting text: {str(e)}"


def summarize_content(text_content: str, max_length: int = 1000) -> str:
    """
    Summarizes the extracted text content using OpenAI GPT.
    """
    try:
        api_key = os.getenv("OPENAI_API_KEY")
        if not api_key or api_key == "your_openai_api_key_here":
            return "OpenAI API key not configured. Cannot generate summary."
        
        client = OpenAI(api_key=api_key)
        
        # Truncate text if too long
        if len(text_content) > 8000:  # Leave room for prompt
            text_content = text_content[:8000] + "..."
        
        prompt = f"""
        Please provide a comprehensive summary of this government document content. 
        Focus on key financial data, policy decisions, economic indicators, and important announcements.
        Keep the summary concise but informative (around {max_length} characters).
        
        Content:
        {text_content}
        """
        
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": "You are a financial analyst specializing in government documents. Provide clear, concise summaries focusing on key financial and economic information."},
                {"role": "user", "content": prompt}
            ],
            max_tokens=500,
            temperature=0.3
        )
        
        return response.choices[0].message.content
        
    except Exception as e:
        return f"Error generating summary: {str(e)}"


def tables_to_records(tables: List[pd.DataFrame], limit: int = 3) -> Dict[str, Any]:
    out = []
    for i, df in enumerate(tables[:limit]):
        out.append({"table_index": i, "columns": list(df.columns.astype(str)), "rows": df.fillna("").to_dict(orient="records")})
    return {"tables": out}


def process_gov_pdf(file_path: str) -> Dict[str, Any]:
    """
    Complete processing of government PDF: extract tables and summarize content.
    """
    result = {
        "tables": [],
        "summary": "",
        "text_content": "",
        "status": "success"
    }
    
    try:
        # Extract tables
        tables = extract_tables_from_pdf(file_path)
        result["tables"] = tables_to_records(tables, limit=5)["tables"]
        
        # Extract text content
        text_content = extract_text_from_pdf(file_path)
        result["text_content"] = text_content[:500]  # Preview of first 500 chars
        
        # Generate summary
        summary = summarize_content(text_content)
        result["summary"] = summary
        
    except Exception as e:
        result["status"] = "error"
        result["error"] = str(e)
    
    return result
