import os
from nltk.stem import WordNetLemmatizer

# Initialize lemmatizer
lemmatizer = WordNetLemmatizer()

desktop = os.path.join(os.path.expanduser("~"), "Desktop")
input_folder = os.path.join(desktop, "clean_articles")
output_folder = os.path.join(desktop, "lemmatized_articles")

os.makedirs(output_folder, exist_ok=True)

for filename in os.listdir(input_folder):
    if filename.endswith(".txt"):
        with open(os.path.join(input_folder, filename), "r", encoding="utf-8") as f:
            text = f.read()

        tokens = text.split()

        # Lemmatization
        lemmatized_tokens = [lemmatizer.lemmatize(word) for word in tokens]

        with open(os.path.join(output_folder, filename), "w", encoding="utf-8") as f:
            f.write(" ".join(lemmatized_tokens))

        print(filename, "→ tokens after lemmatization:", len(lemmatized_tokens))

print("✅ Lemmatization completed successfully")
print("📂 Lemmatized files saved in:", output_folder)
