# compress_index.py
import os
import json
from collections import defaultdict

BASE_DIR = os.path.expanduser("~")
TFIDF_FILE = os.path.join(BASE_DIR, "Desktop", "tfidf_index.json")
OUTPUT_FILE = os.path.join(BASE_DIR, "Desktop", "compressed_index.json")

with open(TFIDF_FILE, "r", encoding="utf-8") as f:
    tfidf_index = json.load(f)

doc_id_map = {}
current_id = 1
for postings in tfidf_index.values():
    for doc in postings.keys():
        if doc not in doc_id_map:
            doc_id_map[doc] = current_id
            current_id += 1

compressed_index = {}
for term, postings in tfidf_index.items():
    doc_ids = sorted(doc_id_map[doc] for doc in postings.keys())
    gaps = []
    prev = 0
    for d in doc_ids:
        gaps.append(d - prev)
        prev = d
    compressed_index[term] = {"gaps": gaps}

with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
    json.dump({"doc_id_map": doc_id_map, "index": compressed_index}, f, indent=2)

print("✅ Compressed index created:", OUTPUT_FILE)
