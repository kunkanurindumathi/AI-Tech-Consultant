
import json
from pathlib import Path
import chromadb

BASE_DIR = Path(__file__).resolve().parent.parent

INPUT_FILE = BASE_DIR / "data" / "processed" / "articles_embeddings.jsonl"
DB_DIR = BASE_DIR / "data" / "chroma_db"

client = chromadb.PersistentClient(path=str(DB_DIR))

collection = client.get_or_create_collection(
    name="brilliant_directories_knowledge",
    metadata={"hnsw:space": "cosine"}
)

batch_size = 500

ids = []
embeddings = []
documents = []
metadatas = []

current_ids = set()
count = 0

print("Updating ChromaDB...")

with INPUT_FILE.open("r", encoding="utf-8") as file:

    for line in file:
        chunk = json.loads(line)

        chunk_id = chunk.get("id") or (
            f"{chunk['url']}__{chunk['chunk_index']}"
        )

        current_ids.add(chunk_id)

        ids.append(chunk_id)
        embeddings.append(chunk["embedding"])
        documents.append(chunk["content"])

        metadata = {
            "url": chunk["url"],
            "title": chunk["title"],
            "chunk_index": chunk["chunk_index"]
        }

        if chunk.get("last_modified") is not None:
            metadata["last_modified"] = str(chunk["last_modified"])

        metadatas.append(metadata)

        if len(ids) == batch_size:

            collection.upsert(
                ids=ids,
                embeddings=embeddings,
                documents=documents,
                metadatas=metadatas
            )

            count += len(ids)
            print("Updated chunks:", count)

            ids = []
            embeddings = []
            documents = []
            metadatas = []

if ids:
    collection.upsert(
        ids=ids,
        embeddings=embeddings,
        documents=documents,
        metadatas=metadatas
    )

    count += len(ids)

# Remove obsolete chunks from ChromaDB
existing = collection.get(include=[])

existing_ids = set(existing["ids"])
obsolete_ids = list(existing_ids - current_ids)

if obsolete_ids:
    collection.delete(ids=obsolete_ids)

print("\nChromaDB synchronization completed!")
print("Chunks processed:", count)
print("Obsolete chunks deleted:", len(obsolete_ids))
print("Total chunks in database:", collection.count())
print("Database location:", DB_DIR)
