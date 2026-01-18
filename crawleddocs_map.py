import os
import json

# -----------------------------
# Paths
# -----------------------------
BASE_DIR = os.path.expanduser("~")
CRAWLED_MAP_FILE = os.path.join(BASE_DIR, "Desktop", "crawled_doc_map.json")

# -----------------------------
# Load crawled document → URL map
# -----------------------------
def load_crawled_doc_map():
    """
    Returns:
        dict: { "crawled_doc_1.txt": "https://example.com", ... }
    """
    if not os.path.exists(CRAWLED_MAP_FILE):
        return {}

    with open(CRAWLED_MAP_FILE, "r", encoding="utf-8") as f:
        return json.load(f)

# -----------------------------
# Check if a document is crawled
# -----------------------------
def is_crawled_doc(doc_name):
    crawled_map = load_crawled_doc_map()
    return doc_name in crawled_map

# -----------------------------
# Get real URL of crawled doc
# -----------------------------
def get_crawled_doc_url(doc_name):
    crawled_map = load_crawled_doc_map()
    return crawled_map.get(doc_name)
