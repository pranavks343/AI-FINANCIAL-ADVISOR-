# frontend/streamlit_app/modules/rag_qa.py
import os
import sys
from pathlib import Path
from typing import List
import tempfile

# Add parent directory to path to import config
sys.path.insert(0, str(Path(__file__).parent.parent))
from config import OPENAI_API_KEY

# LangChain imports
try:
    from langchain_community.vectorstores import FAISS
    from langchain_community.document_loaders import PyPDFLoader, TextLoader, UnstructuredHTMLLoader
    from langchain_text_splitters import RecursiveCharacterTextSplitter
    from langchain_openai import OpenAIEmbeddings, ChatOpenAI
    from langchain_core.prompts import PromptTemplate
    from langchain_core.runnables import RunnablePassthrough
    from langchain_core.output_parsers import StrOutputParser
    LANGCHAIN_AVAILABLE = True
except ImportError:
    LANGCHAIN_AVAILABLE = False

# Vector store directory
VECTOR_DIR = Path(__file__).parent.parent.parent.parent / "models" / "vector_store"
VECTOR_DIR.mkdir(parents=True, exist_ok=True)


def load_any(path: str):
    """Supports: PDF, .txt/.md, .html/.htm"""
    if not LANGCHAIN_AVAILABLE:
        raise ImportError("LangChain is not installed")
    
    ext = Path(path).suffix.lower()
    if ext == ".pdf":
        return PyPDFLoader(path).load()
    if ext in {".txt", ".md"}:
        return TextLoader(path, encoding="utf-8").load()
    if ext in {".html", ".htm"}:
        return UnstructuredHTMLLoader(path).load()
    raise ValueError(f"Unsupported file type: {ext}")


def split_docs(docs, chunk_size=800, chunk_overlap=200):
    """Split documents into chunks with better overlap for retrieval"""
    if not LANGCHAIN_AVAILABLE:
        raise ImportError("LangChain is not installed")
    
    # Smaller chunks with more overlap for better retrieval accuracy
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size, 
        chunk_overlap=chunk_overlap,
        separators=["\n\n", "\n", ". ", " ", ""],  # Better text splitting
        length_function=len
    )
    return splitter.split_documents(docs)


def build_or_update_index(index_name: str, file_paths: List[str]) -> str:
    """Creates or updates a FAISS index"""
    if not LANGCHAIN_AVAILABLE:
        return "Error: LangChain is not installed"
    
    if not OPENAI_API_KEY:
        return "Error: OPENAI_API_KEY not configured"
    
    try:
        all_chunks = []
        for p in file_paths:
            docs = load_any(p)
            chunks = split_docs(docs)
            all_chunks.extend(chunks)

        if not all_chunks:
            return "Error: No content extracted from uploaded files"

        embeddings = OpenAIEmbeddings(api_key=OPENAI_API_KEY)
        index_path = VECTOR_DIR / index_name

        if index_path.exists():
            vs = FAISS.load_local(str(index_path), embeddings, allow_dangerous_deserialization=True)
            vs.add_documents(all_chunks)
            vs.save_local(str(index_path))
        else:
            vs = FAISS.from_documents(all_chunks, embeddings)
            vs.save_local(str(index_path))

        return f"✅ Index '{index_name}' updated with {len(all_chunks)} chunks from {len(file_paths)} file(s)."
    except Exception as e:
        return f"Error building index: {str(e)}"


def list_indexes() -> List[str]:
    """List all available indexes"""
    return [p.name for p in VECTOR_DIR.glob("*") if p.is_dir()]


def delete_index(index_name: str) -> str:
    """Delete an existing index"""
    try:
        import shutil
        index_path = VECTOR_DIR / index_name
        if index_path.exists():
            shutil.rmtree(index_path)
            return f"✅ Index '{index_name}' deleted successfully"
        else:
            return f"❌ Index '{index_name}' not found"
    except Exception as e:
        return f"❌ Error deleting index: {str(e)}"


def query_index(index_name: str, question: str, model: str = "gpt-4o-mini") -> str:
    """Query an index with a question"""
    if not LANGCHAIN_AVAILABLE:
        return "Error: LangChain is not installed"
    
    if not OPENAI_API_KEY:
        return "Error: OPENAI_API_KEY not configured"
    
    try:
        embeddings = OpenAIEmbeddings(api_key=OPENAI_API_KEY)
        index_path = VECTOR_DIR / index_name
        if not index_path.exists():
            return f"❌ Index '{index_name}' not found. Build it first."

        # Load vector store
        vs = FAISS.load_local(str(index_path), embeddings, allow_dangerous_deserialization=True)
        
        # Use MMR (Maximum Marginal Relevance) for better diverse results
        # Increase k to retrieve more documents
        retriever = vs.as_retriever(
            search_type="mmr",  # Better than similarity for diverse results
            search_kwargs={
                "k": 8,  # Retrieve more documents
                "fetch_k": 20,  # Fetch more candidates for MMR
                "lambda_mult": 0.7  # Balance between relevance and diversity
            }
        )

        # Improved prompt template - more encouraging to use context
        template = """You are a helpful financial advisor assistant. Answer the question based on the context provided below.

Context from documents:
{context}

Question: {question}

Instructions:
- Use the information from the context above to answer the question
- Provide a clear, detailed answer based on the context
- If the context contains relevant information, use it to formulate your answer
- Be helpful and informative
- If the context doesn't contain enough information to fully answer the question, explain what you found and what's missing

Answer:"""
        
        prompt = PromptTemplate.from_template(template)
        llm = ChatOpenAI(model=model, temperature=0.3, api_key=OPENAI_API_KEY)  # Slightly higher temp for better responses
        
        # Create the chain using LCEL syntax
        def format_docs(docs):
            if not docs:
                return "No relevant documents found."
            # Include source info for debugging
            formatted = []
            for i, doc in enumerate(docs, 1):
                content = doc.page_content.strip()
                formatted.append(f"[Document {i}]\n{content}")
            return "\n\n".join(formatted)
        
        rag_chain = (
            {"context": retriever | format_docs, "question": RunnablePassthrough()}
            | prompt
            | llm
            | StrOutputParser()
        )
        
        answer = rag_chain.invoke(question)
        
        # Debug: Also show what documents were retrieved
        retrieved_docs = retriever.invoke(question)
        debug_info = f"\n\n_📚 Retrieved {len(retrieved_docs)} relevant document chunks_"
        
        return answer + debug_info
    except Exception as e:
        return f"❌ Error querying index: {str(e)}\n\nPlease ensure:\n1. The index was built successfully\n2. Your OpenAI API key is valid\n3. You have internet connection"


def save_uploaded_files(uploaded_files) -> List[str]:
    """Save uploaded files to temporary directory and return paths"""
    temp_paths = []
    for file in uploaded_files:
        suffix = Path(file.name).suffix
        with tempfile.NamedTemporaryFile(delete=False, suffix=suffix) as tmp:
            tmp.write(file.read())
            temp_paths.append(tmp.name)
    return temp_paths

