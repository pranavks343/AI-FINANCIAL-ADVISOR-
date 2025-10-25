# frontend/streamlit_app/GovData.py
import streamlit as st
import pandas as pd
from modules.gov_data_loader import extract_pdf_tables

def show_gov_data():
    st.title("🏛 Government Data (RBI • SEBI • MoF) – PDF Tables")

    pdf_file = st.file_uploader("Upload a PDF report", type=["pdf"])
    if st.button("Extract Tables"):
        if not pdf_file:
            st.warning("Please upload a PDF.")
        else:
            with st.spinner("Parsing PDF tables..."):
                file_bytes = pdf_file.read()
                payload = extract_pdf_tables(file_bytes, pdf_file.name, limit=3)
                
                if "error" in payload:
                    st.error(payload["error"])
                else:
                    tables = payload.get("tables", [])
                    if not tables:
                        st.info("No tables found.")
                    else:
                        st.success(f"Found {len(tables)} table(s) (showing first 3).")
                        for t in tables:
                            st.markdown(f"**Table {t['table_index']}**")
                            df = pd.DataFrame(t["rows"])
                            st.dataframe(df)
                            st.write("---")
