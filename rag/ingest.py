import os
from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter
from utils.file_parser import load_file
from rag.vector_store import save_vectorstore
from config import CHUNK_SIZE, CHUNK_OVERLAP

def ingest_documents(uploaded_files):
    documents = []
    for file in uploaded_files:
        text = load_file(file)
        documents.append(Document(page_content=text))
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=CHUNK_SIZE,
        chunk_overlap=CHUNK_OVERLAP
    )
    docs = splitter.split_documents(documents)
    save_vectorstore(docs)