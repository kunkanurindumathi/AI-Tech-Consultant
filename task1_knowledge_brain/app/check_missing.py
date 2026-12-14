import json
import hashlib
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

SITEMAP_FILE = BASE_DIR / "data" / "raw" / "sitemap_urls.json"
ARTICLES_FILE = BASE_DIR / "data" / "processed" / "articles_cleaned.jsonl"
HISTORY_FILE = BASE_DIR / "data" / "processed" / "article_history.json"


# Read current sitemap
with open(SITEMAP_FILE, "r", encoding="utf-8") as file:
    urls = json.load(file)

expected_urls = {
    item["url"]
    for item in urls
    if "/support/solutions/articles/" in item["url"]
}


# Read downloaded articles
articles = {}

with open(ARTICLES_FILE, "r", encoding="utf-8") as file:
    for line in file:
        article = json.loads(line)
        articles[article["url"]] = article


downloaded_urls = set(articles.keys())


# Calculate article content hashes
current_hashes = {}

for url, article in articles.items():

    content = article.get("content", "")

    content_hash = hashlib.sha256(
        content.encode("utf-8")
    ).hexdigest()

    current_hashes[url] = content_hash


# Load previous history
if HISTORY_FILE.exists():

    with open(HISTORY_FILE, "r", encoding="utf-8") as file:
        previous = json.load(file)

else:
    previous = {
        "urls": [],
        "hashes": {}
    }


previous_urls = set(previous["urls"])
previous_hashes = previous["hashes"]


# Detect changes
new_articles = expected_urls - previous_urls

deleted_articles = previous_urls - expected_urls

updated_articles = []

for url in current_hashes:

    if url in previous_hashes:

        if current_hashes[url] != previous_hashes[url]:
            updated_articles.append(url)


missing_articles = expected_urls - downloaded_urls


# Save latest history
# Preserve previous hashes for articles that failed to download.
latest_hashes = {
    url: previous_hashes[url]
    for url in previous_hashes
    if url in expected_urls
}

latest_hashes.update(current_hashes)

history = {
    "urls": sorted(expected_urls),
    "hashes": latest_hashes
}

with open(HISTORY_FILE, "w", encoding="utf-8") as file:
    json.dump(history, file, indent=4)


# Display results
print("\nARTICLE FRESHNESS REPORT")
print("=" * 40)

print("Expected articles:", len(expected_urls))
print("Downloaded articles:", len(downloaded_urls))
print("New articles:", len(new_articles))
print("Updated articles:", len(updated_articles))
print("Deleted articles:", len(deleted_articles))
print("Missing downloads:", len(missing_articles))

for url in sorted(new_articles):
    print("NEW:", url)

for url in sorted(updated_articles):
    print("UPDATED:", url)

for url in sorted(deleted_articles):
    print("DELETED:", url)

for url in sorted(missing_articles):
    print("MISSING DOWNLOAD:", url)

if not previous_urls:
    print("\nFirst run: baseline history created.")