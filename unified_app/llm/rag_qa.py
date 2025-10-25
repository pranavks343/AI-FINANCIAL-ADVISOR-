# llm/rag_qa.py
import os
from pathlib import Path
from typing import List, Optional

# LangChain v0.2+ split imports
from langchain_community.vectorstores import FAISS
from langchain_community.document_loaders import PyPDFLoader, TextLoader, UnstructuredHTMLLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter

# OpenAI wrappers
from langchain_openai import OpenAIEmbeddings, ChatOpenAI

from langchain.chains import RetrievalQA

VECTOR_DIR = Path("models/vector_store")
VECTOR_DIR.mkdir(parents=True, exist_ok=True)

# ---------- LOADING ----------
def load_any(path: str):
    """
    Supports: PDF, .txt/.md, .html/.htm
    """
    ext = Path(path).suffix.lower()
    if ext == ".pdf":
        return PyPDFLoader(path).load()
    if ext in {".txt", ".md"}:
        return TextLoader(path, encoding="utf-8").load()
    if ext in {".html", ".htm"}:
        return UnstructuredHTMLLoader(path).load()
    raise ValueError(f"Unsupported file type: {ext}")


def split_docs(docs, chunk_size=1000, chunk_overlap=100):
    splitter = RecursiveCharacterTextSplitter(chunk_size=chunk_size, chunk_overlap=chunk_overlap)
    return splitter.split_documents(docs)


# ---------- BUILD / PERSIST ----------
def build_or_update_index(index_name: str, file_paths: List[str]) -> str:
    """
    Creates or updates a FAISS index under models/vector_store/{index_name}
    """
    all_chunks = []
    for p in file_paths:
        docs = load_any(p)
        chunks = split_docs(docs)
        all_chunks.extend(chunks)

    embeddings = OpenAIEmbeddings()  # uses OPENAI_API_KEY
    index_path = VECTOR_DIR / index_name

    if index_path.exists():
        vs = FAISS.load_local(str(index_path), embeddings, allow_dangerous_deserialization=True)
        vs.add_documents(all_chunks)
        vs.save_local(str(index_path))
    else:
        vs = FAISS.from_documents(all_chunks, embeddings)
        vs.save_local(str(index_path))

    return f"Index '{index_name}' updated with {len(all_chunks)} chunks."


def list_indexes() -> List[str]:
    return [p.name for p in VECTOR_DIR.glob("*") if p.is_dir()]


# ---------- QUERY ----------
def query_index(index_name: str, question: str, model: str = "gpt-4o-mini") -> str:
    embeddings = OpenAIEmbeddings()
    index_path = VECTOR_DIR / index_name
    if not index_path.exists():
        return f"Index '{index_name}' not found. Build it first."

    vs = FAISS.load_local(str(index_path), embeddings, allow_dangerous_deserialization=True)
    retriever = vs.as_retriever(search_kwargs={"k": 5})

    llm = ChatOpenAI(model=model, temperature=0)
    qa = RetrievalQA.from_chain_type(llm=llm, retriever=retriever, chain_type="stuff")
    return qa.run(question)
