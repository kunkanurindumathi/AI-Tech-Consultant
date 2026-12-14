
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



def test_logo_email_classification():
    email = {"subject": "Logo problem", "body": "I need to update my logo."}
    assert classify_email(email) == "logo_and_branding"


def test_payment_email_classification():
    email = {"subject": "Payment issue", "body": "My billing is incorrect."}
    assert classify_email(email) == "payments"


def test_unknown_email_classification():
    email = {"subject": "Hello", "body": "I have a general question."}
    assert classify_email(email) == "other"


def test_existing_category_is_normalized():
    email = {"subject": "Question", "body": "Help", "category": "Website Design"}
    assert classify_email(email) == "website_design"