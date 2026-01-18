import os
import json
import math
from collections import defaultdict

BASE_DIR = os.path.expanduser("~")
INPUT_FOLDER = os.path.join(BASE_DIR, "Desktop", "clean_articles")
OUTPUT_FILE = os.path.join(BASE_DIR, "Desktop", "tfidf_index.json")

docs = {}
for filename in os.listdir(INPUT_FOLDER):
    if filename.endswith(".txt"):
        with open(os.path.join(INPUT_FOLDER, filename), "r", encoding="utf-8") as f:
            docs[filename] = f.read().split()

N = len(docs)
df = defaultdict(int)
for tokens in docs.values():
    for token in set(tokens):
        df[token] += 1

tfidf_index = defaultdict(dict)
for doc, tokens in docs.items():
    tf = defaultdict(int)
    for t in tokens:
        tf[t] += 1
    total_terms = len(tokens)
    for t, count in tf.items():
        idf = math.log((N + 1) / (df[t] + 1)) + 1  # smoothed IDF
        tfidf_index[t][doc] = (count / total_terms) * idf

# Save
with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
    json.dump(tfidf_index, f, indent=2)

print(f"✅ TF-IDF index saved at {OUTPUT_FILE}")
