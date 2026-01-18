import os
import json
import math
import nltk
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer
from nltk.tokenize import word_tokenize
import string

nltk.download('punkt')
nltk.download('stopwords')
nltk.download('wordnet')

BASE_DIR = os.path.expanduser("~")
CLEAN_FOLDER = os.path.join(BASE_DIR, "Desktop", "clean_articles")
TFIDF_FILE = os.path.join(BASE_DIR, "Desktop", "tfidf_index.json")

stop_words = set(stopwords.words('english'))
lemmatizer = WordNetLemmatizer()

# Load TF-IDF index
with open(TFIDF_FILE, "r", encoding="utf-8") as f:
    tf_index = json.load(f)

# Precompute doc lengths and average
doc_lengths = {}
for token, doc_dict in tf_index.items():
    for doc, tf in doc_dict.items():
        doc_lengths[doc] = doc_lengths.get(doc, 0) + tf
N = len(doc_lengths)
avgdl = sum(doc_lengths.values()) / N

def preprocess_query(query):
    query = query.lower()
    query = query.translate(str.maketrans('', '', string.punctuation))
    tokens = word_tokenize(query)
    tokens = [lemmatizer.lemmatize(t) for t in tokens if t not in stop_words]
    return tokens

def bm25_search(query, top_k=5, k1=1.5, b=0.75):
    tokens = preprocess_query(query)
    doc_scores = {}
    for token in tokens:
        if token in tf_index:
            df = len(tf_index[token])
            idf = math.log((N - df + 0.5) / (df + 0.5) + 1)
            for doc, tf in tf_index[token].items():
                dl = doc_lengths[doc]
                score = idf * ((tf * (k1 + 1)) / (tf + k1 * (1 - b + b * dl / avgdl)))
                doc_scores[doc] = doc_scores.get(doc, 0) + score
    ranked = sorted(doc_scores.items(), key=lambda x: x[1], reverse=True)
    return ranked[:top_k]
