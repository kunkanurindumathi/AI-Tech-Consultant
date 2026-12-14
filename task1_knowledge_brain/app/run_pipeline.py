
import subprocess
import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

SCRIPTS = [
    "sitemap.py",
    "scrape_articles.py",
    "clean_articles.py",
    "check_missing.py",
    "preprocess_articles.py",
    "chunk_articles.py",
    "create_embeddings.py",
    "store_embeddings.py"
]

print("\nAI TECH CONSULTANT - KNOWLEDGE PIPELINE")
print("=" * 50)

for script in SCRIPTS:

    script_path = BASE_DIR / script

    print(f"\nRunning: {script}")
    print("-" * 50)

    result = subprocess.run(
        [sys.executable, str(script_path)],
        cwd=str(BASE_DIR),
        check=False
    )

    if result.returncode != 0:
        print(f"\nPipeline stopped! Error in: {script}")
        sys.exit(result.returncode)

print("\n" + "=" * 50)
print("KNOWLEDGE PIPELINE COMPLETED SUCCESSFULLY!")
print("=" * 50)