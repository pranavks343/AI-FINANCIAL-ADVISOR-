# pages/gov_data.py
import streamlit as st
import requests
import pandas as pd
from config import API_BASE

def show_gov_data():
    st.title("🏛 Government Data Analysis")
    st.markdown("Upload government PDFs (RBI, SEBI, Budget documents) to extract tables and get AI-powered summaries.")
    
    # Check if backend is running
    try:
        response = requests.get(f"{API_BASE}/", timeout=10)
        if response.status_code == 200:
            st.success("✅ Backend API is running")
        else:
            st.error("❌ Backend API is not responding")
            return
    except Exception as e:
        st.error(f"❌ Cannot connect to backend API: {str(e)}")
        st.info("Make sure the backend API is running on port 8000")
        return
    
    # File upload section
    st.subheader("📤 Upload Government PDF")
    uploaded_file = st.file_uploader(
        "Choose a PDF file (RBI, SEBI, Budget documents)",
        type=['pdf']
    )
    
    if uploaded_file:
        # Display file info
        st.info(f"📄 **File:** {uploaded_file.name} ({uploaded_file.size:,} bytes)")
        
        # Process button
        if st.button("🔍 Analyze Document", type="primary"):
            with st.spinner("Processing PDF... This may take a few moments."):
                try:
                    # Prepare file for upload
                    files = {"file": (uploaded_file.name, uploaded_file.getvalue(), "application/pdf")}
                    
                    # Call the new API endpoint
                    response = requests.post(f"{API_BASE}/gov/pdf/analyze", files=files, timeout=60)
                    
                    if response.status_code == 200:
                        result = response.json()
                        
                        if result.get("status") == "success":
                            # Display summary
                            st.subheader("📋 Document Summary")
                            st.markdown(f"""
                            <div class="success-box">
                                <h4>🤖 AI-Generated Summary</h4>
                                <p>{result.get('summary', 'No summary available')}</p>
                            </div>
                            """, unsafe_allow_html=True)
                            
                            # Display tables if any
                            tables = result.get('tables', [])
                            if tables:
                                st.subheader("📊 Extracted Tables")
                                for i, table_data in enumerate(tables):
                                    st.markdown(f"**Table {i+1}:**")
                                    df = pd.DataFrame(table_data['rows'])
                                    st.dataframe(df, use_container_width=True)
                            else:
                                st.info("No tables found in the document.")
                            
                            # Display text preview
                            text_preview = result.get('text_content', '')
                            if text_preview:
                                with st.expander("📝 Text Content Preview"):
                                    st.text(text_preview)
                        
                        else:
                            st.error(f"❌ Error processing document: {result.get('error', 'Unknown error')}")
                    
                    else:
                        st.error(f"❌ API Error: {response.status_code} - {response.text}")
                
                except requests.exceptions.Timeout:
                    st.error("⏱️ Request timed out. The document might be too large or complex.")
                except Exception as e:
                    st.error(f"❌ Error processing document: {str(e)}")
    
    else:
        # Show features when no file is uploaded
        st.markdown("### 🚀 Features")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("""
            <div class="metric-card">
                <h4>🤖 AI Summarization</h4>
                <p>Get intelligent summaries of government documents focusing on key financial data and policy decisions</p>
            </div>
            """, unsafe_allow_html=True)
            
            st.markdown("""
            <div class="metric-card">
                <h4>📊 Table Extraction</h4>
                <p>Automatically extract and display tables from PDF documents for easy analysis</p>
            </div>
            """, unsafe_allow_html=True)
        
        with col2:
            st.markdown("""
            <div class="metric-card">
                <h4>📄 Text Analysis</h4>
                <p>Extract and analyze text content from government documents</p>
            </div>
            """, unsafe_allow_html=True)
            
            st.markdown("""
            <div class="metric-card">
                <h4>🏛 Government Focus</h4>
                <p>Specialized for RBI, SEBI, Budget documents and other government financial reports</p>
            </div>
            """, unsafe_allow_html=True)
