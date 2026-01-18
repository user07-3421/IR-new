# vector_store.py
import os
from qdrant_client import QdrantClient
from qdrant_client.http import models
from embed_docs import embed_documents, embed_text, load_documents

QDRANT_URL = "https://80b5aef4-68c6-43be-b3b5-e206e7bbad9d.europe-west3-0.gcp.cloud.qdrant.io"
QDRANT_API_KEY = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJhY2Nlc3MiOiJtIn0.cZe4wmwXDMfVJQ8Wh1W3P0Wy1V8BYtFs0GDQs0Kst6c"
COLLECTION_NAME = "documents"

client = QdrantClient(url=QDRANT_URL, api_key=QDRANT_API_KEY, prefer_grpc=False)

# Ensure collection exists
if not client.collection_exists(COLLECTION_NAME):
    client.create_collection(
        collection_name=COLLECTION_NAME,
        vectors_config=models.VectorParams(size=384, distance=models.Distance.COSINE)
    )
    print(f"✅ Collection '{COLLECTION_NAME}' created.")
else:
    print(f"✅ Collection '{COLLECTION_NAME}' already exists.")

# Load docs & embeddings
docs = load_documents()
embeddings = embed_documents(docs)

# Upload to Qdrant
points = [
    models.PointStruct(
        id=idx,
        vector=vector,
        payload={"doc_name": doc_name, "text": docs[doc_name]}
    )
    for idx, (doc_name, vector) in enumerate(embeddings.items())
]
client.upsert(collection_name=COLLECTION_NAME, points=points)
print(f"✅ Uploaded {len(points)} documents to Qdrant.")

# -----------------------------
# Search Function
# -----------------------------
def search(query_text, top_k=5):
    if not isinstance(query_text, str):
        raise ValueError("query_text must be a string")

    query_vector = embed_text(query_text)

    result = client.query_points(
        collection_name=COLLECTION_NAME,
        query=query_vector,
        limit=top_k,
        with_payload=True
    )

    # ✅ Extract points properly
    points = result.points if hasattr(result, "points") else result[1]

    hits = []
    for hit in points:
        hits.append((
            hit.payload.get("doc_name"),
            hit.score
        ))
    print(len(hits))
    return hits
