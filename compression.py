import os
import json

# -----------------------------
# Paths
# -----------------------------
BASE_DIR = os.path.expanduser("~")
DESKTOP = os.path.join(BASE_DIR, "Desktop")
TFIDF_FILE = os.path.join(DESKTOP, "tfidf_index.json")       # your TF-IDF index
COMPRESSED_FILE = os.path.join(DESKTOP, "compressed_index.json")  # output compressed index

# -----------------------------
# Load TF-IDF index
# -----------------------------
if not os.path.exists(TFIDF_FILE):
    raise FileNotFoundError(f"Cannot find {TFIDF_FILE}. Make sure TF-IDF index exists!")

with open(TFIDF_FILE, "r", encoding="utf-8") as f:
    tfidf_index = json.load(f)

# -----------------------------
# Assign numeric IDs to all documents
# -----------------------------
doc_id_map = {}
current_id = 1
for postings in tfidf_index.values():
    for doc in postings.keys():
        if doc not in doc_id_map:
            doc_id_map[doc] = current_id
            current_id += 1

# -----------------------------
# Compress posting lists with gap encoding
# -----------------------------
compressed_index = {}
for term, postings in tfidf_index.items():
    # Get numeric doc IDs for this term
    doc_ids = sorted(doc_id_map[doc] for doc in postings.keys())

    # Convert to gaps
    gaps = []
    prev = 0
    for d in doc_ids:
        gaps.append(d - prev)
        prev = d

    compressed_index[term] = {"gaps": gaps}

# -----------------------------
# Save compressed index
# -----------------------------
with open(COMPRESSED_FILE, "w", encoding="utf-8") as f:
    json.dump({"doc_id_map": doc_id_map, "index": compressed_index}, f, indent=2)

print("✅ Compressed index created successfully!")
print("Saved as:", COMPRESSED_FILE)
print(f"Total documents indexed: {len(doc_id_map)}")
