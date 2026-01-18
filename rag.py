# rag.py
from vector_store import search as vector_search

def retrieve(query, top_k=5):
    """Return top documents from Qdrant for a query"""
    query = query.strip()
    if not query:
        return []
    return vector_search(query, top_k=top_k)

# Optional placeholder for answer generation
def generate_answer(query):
    return "Answer generation not implemented yet."
