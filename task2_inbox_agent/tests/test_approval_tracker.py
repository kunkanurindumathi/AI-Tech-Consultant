import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[2]
APP_DIR = PROJECT_ROOT / "task2_inbox_agent" / "app"

sys.path.insert(0, str(APP_DIR))

import approval_tracker


def test_auto_send_requires_20_approvals_and_5_quality_checks(tmp_path):

    approval_tracker.FILE_PATH = tmp_path / "approval_history.json"

    for _ in range(20):
        approval_tracker.record_approval("test", True)

    assert approval_tracker.can_auto_send("test") is False

    for _ in range(5):
        approval_tracker.record_quality_result("test", True)

    assert approval_tracker.can_auto_send("test") is True


def test_quality_failure_disables_auto_send(tmp_path):

    approval_tracker.FILE_PATH = tmp_path / "approval_history.json"

    for _ in range(20):
        approval_tracker.record_approval("test", True)

    for _ in range(5):
        approval_tracker.record_quality_result("test", True)

    approval_tracker.record_quality_result("test", False)

    assert approval_tracker.can_auto_send("test") is False


def test_edit_resets_approval_count(tmp_path):

    approval_tracker.FILE_PATH = tmp_path / "approval_history.json"

    for _ in range(20):
        approval_tracker.record_approval("test", True)

    approval_tracker.record_quality_result("test", False)

    assert approval_tracker.can_auto_send("test") is False