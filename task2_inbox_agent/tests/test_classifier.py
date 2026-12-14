
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[2]
APP_DIR = PROJECT_ROOT / "task2_inbox_agent" / "app"

sys.path.insert(0, str(APP_DIR))

from email_reader import read_emails
from email_classifier import classify_email


emails = read_emails()


def test_total_emails():
    assert len(emails) == 50


def test_all_emails_are_classified():
    for email in emails:
        category = classify_email(email)
        assert category is not None
        assert category != ""


def test_category_counts():
    category_counts = {}

    for email in emails:
        category = classify_email(email)
        category_counts[category] = category_counts.get(category, 0) + 1

    assert len(category_counts) == 10

    for count in category_counts.values():
        assert count == 5