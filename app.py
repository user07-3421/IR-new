# app.py
from flask import Flask, request, render_template
import os
import json
from rag import retrieve, generate_answer

app = Flask(__name__)

BASE_DIR = os.path.expanduser("~")
DOCS_FOLDER = os.path.join(BASE_DIR, "Desktop", "all_articles")
CRAWLED_MAP_FILE = os.path.join(BASE_DIR, "Desktop", "crawled_doc_map.json")

def load_documents():
    docs = {}
    for fname in os.listdir(DOCS_FOLDER):
        if fname.endswith(".txt"):
            with open(os.path.join(DOCS_FOLDER, fname), "r", encoding="utf-8") as f:
                docs[fname] = f.read()
    return docs

docs_content = load_documents()

def load_crawled_map():
    if os.path.exists(CRAWLED_MAP_FILE):
        with open(CRAWLED_MAP_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    return {}

crawled_map = load_crawled_map()

def get_snippet(text, length=50):
    words = text.split()
    return " ".join(words[:length]) + "..." if len(words) > length else text

@app.route("/", methods=["GET", "POST"])
def index():
    query = ""
    results = []

    if request.method == "POST":
        query = request.form.get("query", "")
        top_docs = retrieve(query, top_k=5)

        for doc_name, score in top_docs:
            snippet = get_snippet(docs_content.get(doc_name, ""))
            is_crawled = doc_name in crawled_map
            results.append({
                "doc": doc_name,
                "score": round(score, 4),
                "snippet": snippet,
                "is_crawled": is_crawled,
                "url": crawled_map.get(doc_name, None)
            })

    return render_template("index.html", query=query, results=results)

if __name__ == "__main__":
    os.makedirs(DOCS_FOLDER, exist_ok=True)
    app.run(debug=True)
