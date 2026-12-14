
from pathlib import Path
import logging
import re

import chromadb
from sentence_transformers import SentenceTransformer


logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


BASE_DIR = Path(__file__).resolve().parent.parent
DB_DIR = BASE_DIR / "data" / "chroma_db"


logger.info("Loading embedding model...")
model = SentenceTransformer("all-MiniLM-L6-v2")


client = chromadb.PersistentClient(path=str(DB_DIR))

collection = client.get_collection(
    name="brilliant_directories_knowledge"
)


STOP_WORDS = {
    "how", "can", "i", "the", "a", "an", "is", "are",
    "to", "in", "on", "of", "for", "and", "or", "my",
    "me", "what", "where", "when", "do", "does"
}


# Words belonging to the same concept
SYNONYM_GROUPS = {
    "member": {
        "member", "members", "membership", "memberships"
    },
    "level": {
        "level", "levels", "tier", "tiers", "plan", "plans"
    },
    "create": {
        "create", "add", "setup", "set", "configure"
    },
    "manage": {
        "manage", "edit", "update", "change"
    }
}


def get_keywords(text):

    words = re.findall(r"\b[a-z]+\b", text.lower())

    return {
        word for word in words
        if word not in STOP_WORDS
    }


def get_concepts(words):

    concepts = set()

    for word in words:

        found = False

        for concept, related_words in SYNONYM_GROUPS.items():

            if word in related_words:
                concepts.add(concept)
                found = True
                break

        if not found:
            concepts.add(word)

    return concepts


def calculate_scores(question, title, content):

    question_words = get_keywords(question)
    question_concepts = get_concepts(question_words)

    title_words = get_keywords(title)
    content_words = get_keywords(content)

    title_concepts = get_concepts(title_words)
    content_concepts = get_concepts(content_words)

    title_score = len(
        question_concepts.intersection(title_concepts)
    )

    content_score = len(
        question_concepts.intersection(content_concepts)
    )

    return title_score, content_score


def search_knowledge(question, n_results=50, max_articles=3):

    if not question or not question.strip():
        logger.warning("Empty search question received.")
        return []

    total_documents = collection.count()

    if total_documents == 0:
        logger.warning("Knowledge base is empty.")
        return []

    question_embedding = model.encode(
        question.strip()
    ).tolist()

    result_count = min(n_results, total_documents)

    results = collection.query(
        query_embeddings=[question_embedding],
        n_results=result_count
    )

    distances = results["distances"][0]
    documents = results["documents"][0]
    metadatas = results["metadatas"][0]

    logger.info("Search distances: %s", distances)

    candidates = []
    seen_urls = set()

    for i in range(len(documents)):

        distance = distances[i]

        if distance > 0.50:
            continue

        metadata = metadatas[i] or {}

        url = metadata.get("url")
        title = metadata.get("title")
        content = documents[i]

        if not url or not title or not content:
            continue

        if url in seen_urls:
            continue

        seen_urls.add(url)

        title_score, content_score = calculate_scores(
            question,
            title,
            content
        )

        candidates.append({
            "title": title,
            "url": url,
            "content": content,
            "distance": distance,
            "title_score": title_score,
            "content_score": content_score
        })

    # First prefer matching article titles.
    # Then consider matching content and semantic distance.
    candidates.sort(
        key=lambda article: (
            -article["title_score"],
            -article["content_score"],
            article["distance"]
        )
    )

    retrieved_articles = candidates[:max_articles]

    logger.info(
        "Retrieved %s relevant articles.",
        len(retrieved_articles)
    )

    return retrieved_articles


if __name__ == "__main__":

    question = input("Enter your question: ")

    results = search_knowledge(question)

    if not results:
        print("No relevant documentation found.")

    for article in results:

        print("\nTitle:", article["title"])
        print("URL:", article["url"])
        print("Distance:", article["distance"])
        print("Title Score:", article["title_score"])
        print("Content Score:", article["content_score"])
        print("Content:", article["content"])
        print("-" * 50)