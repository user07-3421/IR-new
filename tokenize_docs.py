import os
import re

desktop = os.path.join(os.path.expanduser("~"), "Desktop")
input_folder = os.path.join(desktop, "news_articles")
output_folder = os.path.join(desktop, "tokenized_articles")

os.makedirs(output_folder, exist_ok=True)

for filename in os.listdir(input_folder):
    if filename.endswith(".txt"):
        with open(os.path.join(input_folder, filename), "r", encoding="utf-8") as f:
            text = f.read()

        tokens = re.findall(r'\b[a-zA-Z]+\b', text.lower())

        with open(os.path.join(output_folder, filename), "w", encoding="utf-8") as f:
            f.write(" ".join(tokens))

print("✅ Tokenization completed successfully")
