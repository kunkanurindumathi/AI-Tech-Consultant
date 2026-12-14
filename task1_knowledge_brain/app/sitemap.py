import asyncio
import json
import xml.etree.ElementTree as ET
from pathlib import Path

import httpx

SITEMAP_URL = "https://support.brilliantdirectories.com/support/sitemap.xml"


async def fetch_sitemap():
    async with httpx.AsyncClient(timeout=30) as client:
        response = await client.get(SITEMAP_URL)
        response.raise_for_status()

    root = ET.fromstring(response.content)

    urls = []

    for item in root:
        url = ""
        last_modified = ""

        for child in item:
            if child.tag.endswith("loc"):
                url = child.text

            elif child.tag.endswith("lastmod"):
                last_modified = child.text

        if url:
            urls.append({
                "url": url,
                "last_modified": last_modified
            })

    return urls


async def main():
    urls = await fetch_sitemap()

    project_folder = Path(__file__).resolve().parents[1]
    output_file = project_folder / "data" / "raw" / "sitemap_urls.json"

    with open(output_file, "w", encoding="utf-8") as file:
        json.dump(urls, file, indent=4)

    print("Sitemap fetched successfully!")
    print("Total URLs:", len(urls))
    print("Saved to:", output_file)


if __name__ == "__main__":
    asyncio.run(main())