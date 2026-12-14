
import json
import re
import hashlib
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

INPUT_FILE = BASE_DIR / "data" / "processed" / "articles_cleaned.jsonl"
OUTPUT_FILE = BASE_DIR / "data" / "processed" / "articles_preprocessed.jsonl"


def clean_text(text):
    text = re.sub(r"\s+", " ", text)
    text = re.sub(r"[^\w\s.,!?():;/%@&'\"-]", "", text)
    return text.strip()


def calculate_hash(title, content):
    text = title + " " + content

    return hashlib.sha256(
        text.encode("utf-8")
    ).hexdigest()


# Load previously preprocessed articles
previous_articles = {}

if OUTPUT_FILE.exists():
    with OUTPUT_FILE.open("r", encoding="utf-8") as file:
        for line in file:
            try:
                article = json.loads(line)
                previous_articles[article["url"]] = article
            except (json.JSONDecodeError, KeyError):
                continue


latest_articles = {}
processed = 0
skipped = 0

with INPUT_FILE.open("r", encoding="utf-8") as infile:

    for line in infile:
        article = json.loads(line)

        url = article["url"]
        original_content = article.get("content", "")

        source_hash = calculate_hash(
            article.get("title", ""),
            original_content
        )

        old_article = previous_articles.get(url)

        # Reuse unchanged articles
        if (
            old_article
            and old_article.get("_source_hash") == source_hash
        ):
            latest_articles[url] = old_article
            skipped += 1
            continue

        # Process new or updated articles
        article["title"] = clean_text(article.get("title", ""))
        article["content"] = clean_text(original_content)
        article["_source_hash"] = source_hash

        latest_articles[url] = article
        processed += 1


# Save complete latest dataset
with OUTPUT_FILE.open("w", encoding="utf-8") as outfile:

    for article in latest_articles.values():
        outfile.write(
            json.dumps(article, ensure_ascii=False) + "\n"
        )


print("\nIncremental preprocessing completed!")
print("New or updated articles processed:", processed)
print("Unchanged articles skipped:", skipped)
print("Total articles saved:", len(latest_articles))
print("Saved to:", OUTPUT_FILE)