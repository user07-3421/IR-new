import requests
import os

# ===== Step 1: API Key =====
API_KEY = "a27f593e6eb042dea41d8a2285bbb2c9"  # Replace with your NewsAPI key
URL = "https://newsapi.org/v2/everything"

# ===== Step 2: Desktop folder safely =====
desktop = os.path.join(os.path.expanduser("~"), "Desktop")
folder_path = os.path.join(desktop, "news_articles")
os.makedirs(folder_path, exist_ok=True)  # Creates folder if it doesn't exist

# ===== Step 3: Queries for multiple topics =====
queries = ["technology", "AI", "machine learning"]  # Add more if needed
language = "en"
page_size = 100  # max per request

article_count = 0

for query in queries:
    print(f"\nFetching articles for query: '{query}'")
    params = {
        "q": query,
        "language": language,
        "pageSize": page_size,
        "page": 1,   # free plan: only 1 page per query
        "apiKey": API_KEY
    }

    response = requests.get(URL, params=params)

    if response.status_code != 200:
        print(f"Error fetching articles for '{query}': {response.status_code}")
        continue

    data = response.json()
    articles = data.get("articles", [])

    if not articles:
        print(f"No articles found for '{query}'")
        continue

    for article in articles:
        article_count += 1
        filename = os.path.join(folder_path, f"doc_{article_count}.txt")

        # Safe handling of None values
        title = article.get("title") or "No Title"
        description = article.get("description") or "No Description"
        content = article.get("content") or "No Content"

        with open(filename, "w", encoding="utf-8") as file:
            file.write(title + "\n\n")
            file.write(description + "\n\n")
            file.write(content)

    print(f"Saved {len(articles)} articles for '{query}'")

print(f"\nAll articles saved in: {folder_path}")
print(f"Total articles saved: {article_count}")
