
import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

INPUT_FILE = BASE_DIR / "data" / "processed" / "articles_preprocessed.jsonl"
OUTPUT_FILE = BASE_DIR / "data" / "processed" / "articles_chunks.jsonl"

CHUNK_SIZE = 1000
OVERLAP = 200

# Load existing chunks
previous_chunks = {}

if OUTPUT_FILE.exists():
    with OUTPUT_FILE.open("r", encoding="utf-8") as file:
        for line in file:
            try:
                chunk = json.loads(line)
                previous_chunks.setdefault(chunk["url"], []).append(chunk)
            except (json.JSONDecodeError, KeyError):
                continue

latest_chunks = {}
processed = 0
skipped = 0

with INPUT_FILE.open("r", encoding="utf-8") as infile:

    for line in infile:
        article = json.loads(line)

        url = article["url"]
        source_hash = article.get("_source_hash")

        old_chunks = previous_chunks.get(url, [])

        # Reuse chunks if article content has not changed
        if (
            old_chunks
            and all(
                chunk.get("_source_hash") == source_hash
                for chunk in old_chunks
            )
        ):
            latest_chunks[url] = old_chunks
            skipped += 1
            continue

        # Create chunks for new or updated articles
        content = article.get("content", "")
        article_chunks = []

        start = 0
        chunk_index = 0

        while start < len(content):
            end = start + CHUNK_SIZE

            chunk = {
                "url": url,
                "title": article["title"],
                "chunk_index": chunk_index,
                "content": content[start:end],
                "last_modified": article.get("last_modified"),
                "_source_hash": source_hash
            }

            article_chunks.append(chunk)

            chunk_index += 1
            start += CHUNK_SIZE - OVERLAP

        latest_chunks[url] = article_chunks
        processed += 1


# Save complete latest chunk dataset
count = 0

with OUTPUT_FILE.open("w", encoding="utf-8") as outfile:

    for chunks in latest_chunks.values():
        for chunk in chunks:
            outfile.write(json.dumps(chunk, ensure_ascii=False) + "\n")
            count += 1

print("\nIncremental chunking completed!")
print("New or updated articles chunked:", processed)
print("Unchanged articles skipped:", skipped)
print("Total chunks created:", count)
print("Saved to:", OUTPUT_FILE)