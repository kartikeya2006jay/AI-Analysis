from rag.vector_store import load_vectorstore
from config import TOP_K

def retrieve(query):
    vectorstore = load_vectorstore()
    return vectorstore.similarity_search(query, k=TOP_K)