import os
import math
import json
from collections import defaultdict

# -----------------------------
# Paths
# -----------------------------
BASE_DIR = os.path.expanduser("~")

# IMPORTANT: this folder MUST contain crawled_*.txt files
DOCS_FOLDER = os.path.join(BASE_DIR, "Desktop", "clean_articles")

OUTPUT_FILE = os.path.join(BASE_DIR, "Desktop", "tfidf_index.json")

# -----------------------------
# Read documents
# -----------------------------
docs = {}

for filename in os.listdir(DOCS_FOLDER):
    if filename.endswith(".txt"):
        file_path = os.path.join(DOCS_FOLDER, filename)

        with open(file_path, "r", encoding="utf-8") as f:
            tokens = f.read().lower().split()
            docs[filename] = tokens  # filename = crawled_1.txt

N = len(docs)

if N == 0:
    raise ValueError("❌ No documents found in clean_articles folder")

# -----------------------------
# Document Frequency (DF)
# -----------------------------
df = defaultdict(int)

for tokens in docs.values():
    for token in set(tokens):
        df[token] += 1

# -----------------------------
# Compute TF-IDF
# -----------------------------
tfidf_index = defaultdict(dict)

for doc_name, tokens in docs.items():
    total_terms = len(tokens)
    tf = defaultdict(int)

    for token in tokens:
        tf[token] += 1

    for token, count in tf.items():
        tf_val = count / total_terms
        idf_val = math.log(N / df[token])
        tfidf_index[token][doc_name] = tf_val * idf_val

# -----------------------------
# Save TF-IDF index
# -----------------------------
with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
    json.dump(tfidf_index, f, indent=2)

print("✅ TF-IDF index created successfully")
print("📄 Documents indexed:", N)
print("📁 Output:", OUTPUT_FILE)
