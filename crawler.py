import os
import time
import json
import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin, urlparse

# -----------------------------
# Configuration
# -----------------------------
BASE_DIR = os.path.expanduser("~")
DOCS_FOLDER = os.path.join(BASE_DIR, "Desktop", "clean_articles")
CRAWLED_MAP_FILE = os.path.join(BASE_DIR, "Desktop", "crawled_doc_map.json")

MAX_PAGES = 20          # total pages to crawl
CRAWL_DELAY = 1         # seconds between requests
START_URL = "https://www.geeksforgeeks.org/searching-algorithms/"

# -----------------------------
# Ensure folders and files exist
# -----------------------------
os.makedirs(DOCS_FOLDER, exist_ok=True)

if not os.path.exists(CRAWLED_MAP_FILE):
    with open(CRAWLED_MAP_FILE, "w", encoding="utf-8") as f:
        json.dump({}, f)

# -----------------------------
# Load crawled map
# -----------------------------
def load_crawled_map():
    with open(CRAWLED_MAP_FILE, "r", encoding="utf-8") as f:
        return json.load(f)

# -----------------------------
# Save crawled map
# -----------------------------
def save_crawled_map(crawled_map):
    with open(CRAWLED_MAP_FILE, "w", encoding="utf-8") as f:
        json.dump(crawled_map, f, indent=2)

# -----------------------------
# Extract visible text from page
# -----------------------------
def extract_text(soup):
    for tag in soup(["script", "style", "noscript", "header", "footer", "nav"]):
        tag.decompose()
    return soup.get_text(separator=" ", strip=True)

# -----------------------------
# Crawl function
# -----------------------------
def crawl(start_url):
    visited = set()
    base_domain = urlparse(start_url).netloc
    crawled_map = load_crawled_map()

    def _crawl(url):
        if url in visited or len(visited) >= MAX_PAGES:
            return
        print("Crawling:", url)
        visited.add(url)

        try:
            response = requests.get(url, timeout=5)
            if response.status_code != 200:
                return
            soup = BeautifulSoup(response.text, "html.parser")
            text = extract_text(soup)

            # Save locally
            filename = f"crawled_{len(os.listdir(DOCS_FOLDER)) + 1}.txt"
            filepath = os.path.join(DOCS_FOLDER, filename)
            with open(filepath, "w", encoding="utf-8") as f:
                f.write(text)

            # Update map
            crawled_map[filename] = url
            save_crawled_map(crawled_map)

            # Follow internal links
            for link in soup.find_all("a", href=True):
                next_url = urljoin(url, link["href"])
                if urlparse(next_url).netloc == base_domain:
                    _crawl(next_url)
                    time.sleep(CRAWL_DELAY)

        except Exception as e:
            print("Error crawling:", url, "|", e)

    _crawl(start_url)
    print("✅ Crawling completed. Total pages crawled:", len(visited))

# -----------------------------
# Run crawler
# -----------------------------
if __name__ == "__main__":
    crawl(START_URL)
