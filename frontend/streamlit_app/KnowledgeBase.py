# frontend/streamlit_app/KnowledgeBase.py
import os
import streamlit as st
from config import OPENAI_API_KEY
from modules.rag_qa import (
    LANGCHAIN_AVAILABLE,
    build_or_update_index,
    list_indexes,
    query_index,
    save_uploaded_files,
    delete_index,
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
    if not OPENAI_API_KEY:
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

    # Show existing indexes
    existing_indexes = list_indexes()
    if existing_indexes:
        st.info(f"📂 Existing indexes: {', '.join(existing_indexes)}")
    
    # Build / Update index
    st.subheader("📤 Build or Update an Index")
    st.caption("Upload new documents to create a new index or add to an existing one")
    
    col1, col2 = st.columns([3, 1])
    with col1:
        index_name = st.text_input("Index Name", "my_financial_docs", help="Use letters, numbers, and underscores only")
    with col2:
        st.write("")
        st.write("")
        if existing_indexes and index_name in existing_indexes:
            st.warning("⚠️ Will update")
        else:
            st.success("✨ New index")
    
    uploaded_files = st.file_uploader(
        "Upload files (PDF/HTML/MD/TXT)", 
        type=["pdf", "html", "htm", "md", "txt"], 
        accept_multiple_files=True,
        help="Upload investment guides, financial reports, or any documents you want to query"
    )

    col_build, col_delete = st.columns([1, 1])
    
    with col_build:
        if st.button("📤 Upload & Build Index", type="primary"):
            if not uploaded_files:
                st.warning("Please upload at least one file.")
            else:
                with st.spinner("Processing documents and building index..."):
                    try:
                        # Save uploaded files to temp directory
                        file_paths = save_uploaded_files(uploaded_files)
                        
                        # Build index
                        result = build_or_update_index(index_name, file_paths)
                        st.success(result)
                        st.info(f"📂 Available indexes: {', '.join(list_indexes())}")
                        
                        # Clean up temp files
                        for path in file_paths:
                            try:
                                os.unlink(path)
                            except:
                                pass
                    except Exception as e:
                        st.error(f"Error: {str(e)}")
    
    with col_delete:
        if existing_indexes:
            if st.button("🗑️ Delete Selected Index", help=f"Delete '{index_name}' index"):
                if index_name in existing_indexes:
                    result = delete_index(index_name)
                    st.info(result)
                    st.rerun()
                else:
                    st.warning(f"Index '{index_name}' doesn't exist")

    st.divider()

    # Query
    st.subheader("💬 Query an Index")
    st.caption("Ask questions about your uploaded documents")
    indexes = list_indexes()
    
    if not indexes:
        st.info("📝 No indexes available. Please build an index first by uploading documents above.")
    else:
        query_idx = st.selectbox("Choose Index", indexes, help="Select which knowledge base to query")
        question = st.text_area(
            "Your question", 
            "What is SIP and how does it work?",
            help="Ask anything about the documents in the selected index"
        )
        
        if st.button("🔍 Ask Question", type="primary"):
            if not query_idx:
                st.warning("Please choose an index.")
            else:
                with st.spinner("🤔 Searching documents and generating answer..."):
                    answer = query_index(query_idx, question)
                    st.success("✅ Answer")
                    st.markdown(answer)
                    
        # Help section
        with st.expander("💡 Tips for better results"):
            st.markdown("""
            - **Be specific**: Instead of "tell me about investing", ask "What are the benefits of SIP investing?"
            - **Ask one thing at a time**: Break complex questions into smaller ones
            - **Reference the content**: If you uploaded a mutual funds guide, ask about mutual funds
            - **Rebuild if needed**: If answers are poor, try deleting and rebuilding the index with your documents
            """)
