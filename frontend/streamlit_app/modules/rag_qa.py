# frontend/streamlit_app/modules/rag_qa.py
import os
from pathlib import Path
from typing import List
import tempfile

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


def split_docs(docs, chunk_size=1000, chunk_overlap=100):
    """Split documents into chunks"""
    if not LANGCHAIN_AVAILABLE:
        raise ImportError("LangChain is not installed")
    
    splitter = RecursiveCharacterTextSplitter(chunk_size=chunk_size, chunk_overlap=chunk_overlap)
    return splitter.split_documents(docs)


def build_or_update_index(index_name: str, file_paths: List[str]) -> str:
    """Creates or updates a FAISS index"""
    if not LANGCHAIN_AVAILABLE:
        return "Error: LangChain is not installed"
    
    try:
        all_chunks = []
        for p in file_paths:
            docs = load_any(p)
            chunks = split_docs(docs)
            all_chunks.extend(chunks)

        embeddings = OpenAIEmbeddings()
        index_path = VECTOR_DIR / index_name

        if index_path.exists():
            vs = FAISS.load_local(str(index_path), embeddings, allow_dangerous_deserialization=True)
            vs.add_documents(all_chunks)
            vs.save_local(str(index_path))
        else:
            vs = FAISS.from_documents(all_chunks, embeddings)
            vs.save_local(str(index_path))

        return f"Index '{index_name}' updated with {len(all_chunks)} chunks."
    except Exception as e:
        return f"Error building index: {str(e)}"


def list_indexes() -> List[str]:
    """List all available indexes"""
    return [p.name for p in VECTOR_DIR.glob("*") if p.is_dir()]


def query_index(index_name: str, question: str, model: str = "gpt-4o-mini") -> str:
    """Query an index with a question"""
    if not LANGCHAIN_AVAILABLE:
        return "Error: LangChain is not installed"
    
    try:
        embeddings = OpenAIEmbeddings()
        index_path = VECTOR_DIR / index_name
        if not index_path.exists():
            return f"Index '{index_name}' not found. Build it first."

        vs = FAISS.load_local(str(index_path), embeddings, allow_dangerous_deserialization=True)
        retriever = vs.as_retriever(search_kwargs={"k": 5})

        # Create a prompt template
        template = """Use the following pieces of context to answer the question at the end. 
        If you don't know the answer, just say that you don't know, don't try to make up an answer.

        {context}

        Question: {question}
        Answer:"""
        
        prompt = PromptTemplate.from_template(template)
        llm = ChatOpenAI(model=model, temperature=0)
        
        # Create the chain using the new LCEL syntax
        def format_docs(docs):
            return "\n\n".join(doc.page_content for doc in docs)
        
        rag_chain = (
            {"context": retriever | format_docs, "question": RunnablePassthrough()}
            | prompt
            | llm
            | StrOutputParser()
        )
        
        return rag_chain.invoke(question)
    except Exception as e:
        return f"Error querying index: {str(e)}"


def save_uploaded_files(uploaded_files) -> List[str]:
    """Save uploaded files to temporary directory and return paths"""
    temp_paths = []
    for file in uploaded_files:
        suffix = Path(file.name).suffix
        with tempfile.NamedTemporaryFile(delete=False, suffix=suffix) as tmp:
            tmp.write(file.read())
            temp_paths.append(tmp.name)
    return temp_paths

