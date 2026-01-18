# embed_docs.py
from sentence_transformers import SentenceTransformer

model = SentenceTransformer("all-MiniLM-L6-v2")  # or your preferred model

def embed_text(text):
    """Embed a single text string into a vector"""
    if not isinstance(text, str):
        raise ValueError("query_text must be a string")
    return model.encode(text).tolist()  # convert to list for Qdrant

def embed_documents(docs):
    """Embed multiple documents. `docs` is a dict {doc_name: text}"""
    embeddings = {}
    for doc_name, text in docs.items():
        embeddings[doc_name] = embed_text(text)
    return embeddings

def load_documents(folder_path=None):
    """Load .txt documents from a folder"""
    import os
    if folder_path is None:
        folder_path = os.path.expanduser("~/Desktop/all_articles")
    docs = {}
    for fname in os.listdir(folder_path):
        if fname.endswith(".txt"):
            with open(os.path.join(folder_path, fname), "r", encoding="utf-8") as f:
                docs[fname] = f.read()
    return docs
