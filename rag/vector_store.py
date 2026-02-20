import os
from langchain_community.vectorstores import FAISS
from langchain_openai import OpenAIEmbeddings
from config import EMBEDDING_MODEL, VECTOR_DB_PATH

def get_embeddings():
    return OpenAIEmbeddings(model=EMBEDDING_MODEL)

def save_vectorstore(docs):
    embeddings = get_embeddings()
    vectorstore = FAISS.from_documents(docs, embeddings)
    os.makedirs(VECTOR_DB_PATH, exist_ok=True)
    vectorstore.save_local(VECTOR_DB_PATH)

def load_vectorstore():
    embeddings = get_embeddings()
    return FAISS.load_local(VECTOR_DB_PATH, embeddings, allow_dangerous_deserialization=True)