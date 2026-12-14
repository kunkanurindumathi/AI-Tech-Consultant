
import json
from pathlib import Path
from sentence_transformers import SentenceTransformer

BASE_DIR = Path(__file__).resolve().parent.parent

INPUT_FILE = BASE_DIR / "data" / "processed" / "articles_chunks.jsonl"
OUTPUT_FILE = BASE_DIR / "data" / "processed" / "articles_embeddings.jsonl"

print("Loading embedding model...")

model = SentenceTransformer("all-MiniLM-L6-v2")

print("Model loaded successfully!")

# Load existing embeddings
previous_embeddings = {}

if OUTPUT_FILE.exists():
    with OUTPUT_FILE.open("r", encoding="utf-8") as file:
        for line in file:
            try:
                chunk = json.loads(line)
                previous_embeddings[chunk["id"]] = chunk
            except (json.JSONDecodeError, KeyError):
                continue

latest_embeddings = []
processed = 0
skipped = 0

with INPUT_FILE.open("r", encoding="utf-8") as infile:

    for line in infile:
        chunk = json.loads(line)

        chunk_id = f"{chunk['url']}__{chunk['chunk_index']}"

        old_chunk = previous_embeddings.get(chunk_id)

        # Reuse embedding if chunk content has not changed
        if (
            old_chunk
            and old_chunk.get("_source_hash") == chunk.get("_source_hash")
            and old_chunk.get("content") == chunk.get("content")
            and old_chunk.get("title") == chunk.get("title")
        ):
            latest_embeddings.append(old_chunk)
            skipped += 1
            continue

        text = chunk["title"] + " " + chunk["content"]

        embedding = model.encode(text).tolist()

        chunk["id"] = chunk_id
        chunk["embedding"] = embedding

        latest_embeddings.append(chunk)
        processed += 1

        if processed % 100 == 0:
            print("New embeddings generated:", processed)


# Save complete latest embedding dataset
with OUTPUT_FILE.open("w", encoding="utf-8") as outfile:

    for chunk in latest_embeddings:
        outfile.write(json.dumps(chunk, ensure_ascii=False) + "\n")

print("\nIncremental embedding generation completed!")
print("New embeddings generated:", processed)
print("Existing embeddings reused:", skipped)
print("Total embeddings:", len(latest_embeddings))
print("Saved to:", OUTPUT_FILE)