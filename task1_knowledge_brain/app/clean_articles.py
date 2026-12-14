import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

INPUT_FILE = BASE_DIR / "data" / "processed" / "articles.jsonl"
OUTPUT_FILE = BASE_DIR / "data" / "processed" / "articles_cleaned.jsonl"

kept = 0
removed = 0

with INPUT_FILE.open("r", encoding="utf-8") as infile, OUTPUT_FILE.open("w", encoding="utf-8") as outfile:
    for line in infile:
        try:
            article = json.loads(line)
        except json.JSONDecodeError:
            removed += 1
            continue

        url = article.get("url", "")

        if "/support/solutions/articles/" in url:
            outfile.write(json.dumps(article, ensure_ascii=False) + "\n")
            kept += 1
        else:
            removed += 1

print("Cleaning completed!")
print("Individual articles kept:", kept)
print("Other records skipped:", removed)
print("Saved to:", OUTPUT_FILE)