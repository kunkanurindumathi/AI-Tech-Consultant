
import asyncio
import json
from pathlib import Path

import httpx
from bs4 import BeautifulSoup

BASE_DIR = Path(__file__).resolve().parent.parent

INPUT_FILE = BASE_DIR / "data" / "raw" / "sitemap_urls.json"
OUTPUT_FILE = BASE_DIR / "data" / "processed" / "articles.jsonl"
FAILED_FILE = BASE_DIR / "data" / "processed" / "failed_articles.jsonl"

MAX_ARTICLES = 1560
DELAY = 1


def extract_article(html, url, last_modified):
    soup = BeautifulSoup(html, "html.parser")

    for tag in soup(["script", "style", "nav", "footer", "header"]):
        tag.decompose()

    title = soup.title.get_text(strip=True) if soup.title else ""

    content = soup.find("article") or soup.find("main")

    if content is None:
        content = soup.body

    text = content.get_text(separator="\n", strip=True) if content else ""

    return {
        "url": url,
        "title": title,
        "content": text,
        "last_modified": last_modified
    }


async def main():

    with INPUT_FILE.open("r", encoding="utf-8") as file:
        urls = json.load(file)

    article_urls = [
        item for item in urls
        if "/support/solutions/articles/" in item["url"]
    ]

    # Load previously downloaded articles
    articles = {}

    if OUTPUT_FILE.exists():
        with OUTPUT_FILE.open("r", encoding="utf-8") as file:
            for line in file:
                try:
                    article = json.loads(line)
                    articles[article["url"]] = article
                except (json.JSONDecodeError, KeyError):
                    continue

    count = 0
    skipped = 0

    async with httpx.AsyncClient(
        timeout=30,
        follow_redirects=True,
        headers={"User-Agent": "AI-Tech-Consultant-Research-Bot"}
    ) as client:

        for item in article_urls:

            url = item["url"]
            new_date = item.get("last_modified")

            old_article = articles.get(url)

            # Skip articles that have not changed
            if old_article and old_article.get("last_modified") == new_date:
                skipped += 1
                continue

            try:
                response = await client.get(url)
                response.raise_for_status()

                article = extract_article(
                    response.text,
                    url,
                    new_date
                )

                # Replace old article or add new article
                articles[url] = article

                count += 1

                print(f"Downloaded/Updated {count}: {article['title']}")

                await asyncio.sleep(DELAY)

            except Exception as error:

                failure = {
                    "url": url,
                    "error": str(error)
                }

                if isinstance(error, httpx.HTTPStatusError):
                    failure["status_code"] = error.response.status_code

                with FAILED_FILE.open("a", encoding="utf-8") as file:
                    file.write(json.dumps(failure, ensure_ascii=False) + "\n")

                print(f"Failed: {url} - {error}")

            if count >= MAX_ARTICLES:
                break

    # Save all articles, preserving unchanged and failed-download records
    with OUTPUT_FILE.open("w", encoding="utf-8") as file:
        for article in articles.values():
            file.write(json.dumps(article, ensure_ascii=False) + "\n")

    print("\nScraping completed!")
    print("New or updated articles:", count)
    print("Unchanged articles skipped:", skipped)
    print("Total articles saved:", len(articles))
    print("Saved to:", OUTPUT_FILE)


if __name__ == "__main__":
    asyncio.run(main())