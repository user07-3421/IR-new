import os
import re
import nltk
from nltk.corpus import stopwords

# Load English stopwords
stop_words = set(stopwords.words('english'))

desktop = os.path.join(os.path.expanduser("~"), "Desktop")
input_folder = os.path.join(desktop, "tokenized_articles")
output_folder = os.path.join(desktop, "clean_articles")

os.makedirs(output_folder, exist_ok=True)

for filename in os.listdir(input_folder):
    if filename.endswith(".txt"):
        with open(os.path.join(input_folder, filename), "r", encoding="utf-8") as f:
            text = f.read()

        tokens = text.split()  # already tokenized

        # Stopword removal
        filtered_tokens = [word for word in tokens if word not in stop_words]

        with open(os.path.join(output_folder, filename), "w", encoding="utf-8") as f:
            f.write(" ".join(filtered_tokens))

        print(filename, "→ tokens after stopword removal:", len(filtered_tokens))

print("✅ Stopword removal completed")
print("📂 Clean files saved in:", output_folder)
