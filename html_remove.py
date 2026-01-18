import os
import re
from bs4 import BeautifulSoup

desktop = os.path.join(os.path.expanduser("~"), "Desktop")
input_folder = os.path.join(desktop, "lemmatized_articles")
output_folder = os.path.join(desktop, "html_cleaned_articles")
os.makedirs(output_folder, exist_ok=True)

for filename in os.listdir(input_folder):
    if filename.endswith(".txt"):
        with open(os.path.join(input_folder, filename), 'r', encoding='utf-8') as f:
            text = f.read()

        # Option A: BeautifulSoup for real HTML
        soup = BeautifulSoup(text, 'html.parser')
        clean_text = soup.get_text()

        # Option B: Remove plain HTML-like tokens ('ul', 'li')
        clean_text = re.sub(r'\b(?:ul|li)\b', '', clean_text)

        # Remove extra spaces / newlines
        clean_text = ' '.join(clean_text.split())

        with open(os.path.join(output_folder, filename), 'w', encoding='utf-8') as f:
            f.write(clean_text)

        print(filename, "→ cleaned HTML tags / ul-li tokens")

print("✅ All files cleaned")
