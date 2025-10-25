# pages/knowledge_base.py
import streamlit as st
import requests
from config import API_BASE

def show_knowledge_base():
    st.title("📚 Knowledge Base (RAG)")
    st.markdown("Upload documents and ask questions using AI-powered retrieval.")
    
    # Check if backend is running
    try:
        idx_resp = requests.get(f"{API_BASE}/rag/indexes", timeout=30)
        if idx_resp.status_code == 200:
            indexes = idx_resp.json().get("indexes", [])
            st.success("✅ Backend API is running")
        else:
            st.error("❌ Backend API is not responding")
            return
    except Exception as e:
        st.error(f"❌ Cannot connect to backend API: {str(e)}")
        st.info("Make sure the backend API is running on port 8000")
        return
    
    # Display available indexes
    if indexes:
        st.subheader("📋 Available Knowledge Bases")
        for idx in indexes:
            st.write(f"• {idx}")
    else:
        st.info("No knowledge bases available yet. Upload some documents to get started!")
    
    # File upload section
    st.subheader("📤 Upload Documents")
    uploaded_files = st.file_uploader(
        "Choose files to add to knowledge base",
        accept_multiple_files=True,
        type=['pdf', 'txt', 'md', 'html']
    )
    
    if uploaded_files:
        index_name = st.text_input("Enter knowledge base name:", value="default")
        
        if st.button("Build Knowledge Base"):
            # This would need to be implemented with proper file handling
            st.info("File upload functionality will be implemented here.")
    
    # Query section
    st.subheader("❓ Ask Questions")
    if indexes:
        selected_index = st.selectbox("Select knowledge base:", indexes)
        question = st.text_area("Enter your question:")
        
        if st.button("Get Answer"):
            if question:
                try:
                    response = requests.post(
                        f"{API_BASE}/rag/query",
                        json={
                            "index_name": selected_index,
                            "question": question,
                            "model": "gpt-4o-mini"
                        },
                        timeout=60
                    )
                    if response.status_code == 200:
                        answer = response.json().get("answer", "No answer received")
                        st.success("💡 Answer:")
                        st.markdown(answer)
                    else:
                        st.error(f"Error: {response.status_code}")
                except Exception as e:
                    st.error(f"Error getting answer: {str(e)}")
            else:
                st.warning("Please enter a question.")
    else:
        st.info("Upload some documents first to ask questions.")
