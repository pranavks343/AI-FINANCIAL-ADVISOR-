# frontend/streamlit_app/KnowledgeBase.py
import os
import streamlit as st
from modules.rag_qa import (
    LANGCHAIN_AVAILABLE,
    build_or_update_index,
    list_indexes,
    query_index,
    save_uploaded_files,
)

def show_knowledge_base():
    st.title("📚 Knowledge Base (RAG)")
    st.caption("Upload Investopedia/Zerodha/Gov reports (PDF/HTML/MD/TXT), build an index, and ask questions.")

    # Check if LangChain dependencies are installed
    if not LANGCHAIN_AVAILABLE:
        st.error("⚠️ LangChain dependencies missing")
        st.markdown(
            """
            The Knowledge Base feature depends on LangChain and FAISS. Install the
            project's requirements and restart the app:
            """
        )
        st.code("pip install -r requirements.txt", language="bash")
        st.markdown(
            "If you prefer a manual install, ensure these packages are available: "
            "`langchain`, `langchain-community`, `langchain-openai`, "
            "`langchain-text-splitters`, `faiss-cpu`."
        )
        return

    # Check if OpenAI API key is configured
    if not os.getenv("OPENAI_API_KEY"):
        st.error("⚠️ **OpenAI API Key Required**")
        st.markdown("""
        To use the Knowledge Base (RAG), you need to set up your OpenAI API key:
        
        1. **Get an API key**: Visit [OpenAI Platform](https://platform.openai.com/api-keys)
        2. **Set environment variable**: 
           - **Windows**: `set OPENAI_API_KEY=your_key_here`
           - **Mac/Linux**: `export OPENAI_API_KEY=your_key_here`
        3. **Or create a .env file** in the project root:
           ```
           OPENAI_API_KEY=your_key_here
           ```
        4. **Restart the application**
        """)
        return

    # Build / Update index
    st.subheader("Build or Update an Index")
    index_name = st.text_input("Index Name", "pf_guides")
    uploaded_files = st.file_uploader(
        "Upload files (PDF/HTML/MD/TXT)", type=["pdf", "html", "htm", "md", "txt"], accept_multiple_files=True
    )

    if st.button("Upload & Build Index"):
        if not uploaded_files:
            st.warning("Please upload at least one file.")
        else:
            with st.spinner("Uploading and building index..."):
                try:
                    # Save uploaded files to temp directory
                    file_paths = save_uploaded_files(uploaded_files)
                    
                    # Build index
                    result = build_or_update_index(index_name, file_paths)
                    st.success(result)
                    st.write("Available indexes:", list_indexes())
                    
                    # Clean up temp files
                    for path in file_paths:
                        try:
                            os.unlink(path)
                        except:
                            pass
                except Exception as e:
                    st.error(f"Error: {str(e)}")

    st.divider()

    # Query
    st.subheader("Query an Index")
    indexes = list_indexes()
    
    if not indexes:
        st.info("No indexes available. Please build an index first.")
    else:
        query_idx = st.selectbox("Choose Index", indexes)
        question = st.text_area("Your question", "Explain SIP in simple words.")
        
        if st.button("Ask"):
            if not query_idx:
                st.warning("Please choose an index.")
            else:
                with st.spinner("Thinking..."):
                    answer = query_index(query_idx, question)
                    st.success("Answer")
                    st.write(answer)
