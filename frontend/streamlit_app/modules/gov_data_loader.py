# frontend/streamlit_app/modules/gov_data_loader.py
from typing import List, Dict, Any
import pandas as pd
import tempfile

try:
    import tabula
    TABULA_AVAILABLE = True
except ImportError:
    TABULA_AVAILABLE = False


def extract_tables_from_pdf(file_path: str) -> List[pd.DataFrame]:
    """Extracts tables from a PDF (RBI Bulletins, SEBI reports, Budget docs)"""
    if not TABULA_AVAILABLE:
        return []
    
    try:
        tables = tabula.read_pdf(file_path, pages="all", multiple_tables=True)
        return tables or []
    except Exception as e:
        print(f"Error extracting tables: {e}")
        return []


def tables_to_records(tables: List[pd.DataFrame], limit: int = 3) -> Dict[str, Any]:
    """Convert tables to JSON-serializable records"""
    out = []
    for i, df in enumerate(tables[:limit]):
        out.append({
            "table_index": i,
            "columns": list(df.columns.astype(str)),
            "rows": df.fillna("").to_dict(orient="records")
        })
    return {"tables": out}


def extract_pdf_tables(file_bytes: bytes, filename: str, limit: int = 3) -> Dict[str, Any]:
    """Extract tables from uploaded PDF file"""
    if not TABULA_AVAILABLE:
        return {"error": "tabula-py is not installed. Install it with: pip install tabula-py"}
    
    # Save to temporary file
    with tempfile.NamedTemporaryFile(delete=False, suffix='.pdf') as tmp:
        tmp.write(file_bytes)
        tmp_path = tmp.name
    
    try:
        tables = extract_tables_from_pdf(tmp_path)
        return tables_to_records(tables, limit)
    except Exception as e:
        return {"error": f"Failed to extract tables: {str(e)}"}
    finally:
        # Clean up temp file
        import os
        try:
            os.unlink(tmp_path)
        except:
            pass

