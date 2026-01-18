import os
import json
import nltk
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer
from nltk.tokenize import word_tokenize
import string
import math

# -----------------------------
# 1️⃣ Load TF (term frequency) index
# -----------------------------
desktop = os.path.join(os.path.expanduser("~"), "Desktop")
tfidf_filename = "tfidf_index.json"  # assumes this stores tf per doc, not pure TF-IDF
tfidf_path = os.path.join(desktop, tfidf_filename)

if not os.path.exists(tfidf_path):
    raise FileNotFoundError(f"Cannot find {tfidf_filename} on Desktop. Please check your file.")

with open(tfidf_path, "r", encoding="utf-8") as f:
    tf_index = json.load(f)

# -----------------------------
# 2️⃣ Compute document lengths and total docs
# -----------------------------
doc_lengths = {}
for token, doc_dict in tf_index.items():
    for doc, tf in doc_dict.items():
        doc_lengths[doc] = doc_lengths.get(doc, 0) + tf

N = len(doc_lengths)                 # total number of documents
avgdl = sum(doc_lengths.values()) / N  # average document length

# -----------------------------
# 3️⃣ Query preprocessing
# -----------------------------
nltk.download('punkt')
nltk.download('stopwords')
nltk.download('wordnet')

stop_words = set(stopwords.words('english'))
lemmatizer = WordNetLemmatizer()

def preprocess_query(query):
    query = query.lower()
    query = query.translate(str.maketrans('', '', string.punctuation))
    tokens = word_tokenize(query)
    tokens = [t for t in tokens if t not in stop_words]
    tokens = [lemmatizer.lemmatize(t) for t in tokens]
    return tokens

# -----------------------------
# 4️⃣ BM25 ranking
# -----------------------------
def bm25_search(query, top_k=5, k1=1.5, b=0.75):
    tokens = preprocess_query(query)
    doc_scores = {}

    for token in tokens:
        if token in tf_index:
            df = len(tf_index[token])  # document frequency of token
            idf = math.log((N - df + 0.5) / (df + 0.5) + 1)  # BM25 IDF formula

            for doc, tf in tf_index[token].items():
                dl = doc_lengths[doc]  # document length
                # BM25 term score
                score = idf * ((tf * (k1 + 1)) / (tf + k1 * (1 - b + b * (dl / avgdl))))
                doc_scores[doc] = doc_scores.get(doc, 0) + score

    ranked_docs = sorted(doc_scores.items(), key=lambda x: x[1], reverse=True)
    return ranked_docs[:top_k]

# -----------------------------
# 5️⃣ Example usage
# -----------------------------
query = "Information Retrieval System"
results = bm25_search(query, top_k=5)

print(f"Top documents for query: '{query}'")
for doc, score in results:
    print(f"{doc} → Score: {score:.4f}")
