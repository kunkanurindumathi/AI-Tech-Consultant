import sys
from pathlib import Path
APP_DIR = Path(__file__).resolve().parents[1] / "app"
sys.path.insert(0, str(APP_DIR))
import approval_tracker
from email_classifier import classify_email
def test_website_design_email_classification():
    email = {"subject": "Font change", "body": "Please change the font."}
    assert classify_email(email) == "website_design"
def test_membership_email_classification():
    email = {"subject": "Member account", "body": "Help with membership."}
    assert classify_email(email) == "membership"
def test_domain_email_classification():
    email = {"subject": "Domain problem", "body": "My domain is not working."}
    assert classify_email(email) == "domain_and_website"
def test_notification_email_classification():
    email = {"subject": "Notifications", "body": "I need email notifications."}
    assert classify_email(email) == "email_settings"
def test_directory_email_classification():
    email = {"subject": "Listing issue", "body": "My listing is missing."}
    assert classify_email(email) == "search_and_directory"
def test_unchanged_approval_false_resets_count(tmp_path, monkeypatch):
    monkeypatch.setattr(approval_tracker, "FILE_PATH", tmp_path / "history.json")
    for _ in range(5):
        approval_tracker.record_approval("logo", True)
    approval_tracker.record_approval("logo", False)
    assert approval_tracker.load_history()["logo"]["unchanged_approvals"] == 0
def test_approval_counts_are_separate_by_category(tmp_path, monkeypatch):
    monkeypatch.setattr(approval_tracker, "FILE_PATH", tmp_path / "history.json")
    approval_tracker.record_approval("logo", True)
    approval_tracker.record_approval("payments", True)
    history = approval_tracker.load_history()
    assert history["logo"]["unchanged_approvals"] == 1
    assert history["payments"]["unchanged_approvals"] == 1
def test_quality_history_keeps_only_latest_five(tmp_path, monkeypatch):
    monkeypatch.setattr(approval_tracker, "FILE_PATH", tmp_path / "history.json")
    for result in [False, True, True, True, True, True]:
        approval_tracker.record_quality_result("logo", result)
    history = approval_tracker.load_history()
    assert history["logo"]["quality_checks"] == [True, True, True, True, True]
def test_four_quality_checks_are_not_enough(tmp_path, monkeypatch):
    monkeypatch.setattr(approval_tracker, "FILE_PATH", tmp_path / "history.json")
    for _ in range(20):
        approval_tracker.record_approval("logo", True)
    for _ in range(4):
        approval_tracker.record_quality_result("logo", True)
    assert approval_tracker.can_auto_send("logo") is False
def test_old_integer_history_is_migrated(tmp_path, monkeypatch):
    path = tmp_path / "history.json"
    path.write_text('{"logo": 12}', encoding="utf-8")
    monkeypatch.setattr(approval_tracker, "FILE_PATH", path)
    history = approval_tracker.load_history()
    assert history["logo"]["unchanged_approvals"] == 12
    assert history["logo"]["quality_checks"] == []
