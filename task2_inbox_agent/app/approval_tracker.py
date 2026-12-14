import json
from pathlib import Path


FILE_PATH = (
    Path(__file__).resolve().parent.parent
    / "data"
    / "approval_history.json"
)


def load_history():

    if FILE_PATH.exists():
        with open(FILE_PATH, "r", encoding="utf-8") as file:
            history = json.load(file)

        # Convert old approval counts into the new format
        for email_kind, value in history.items():
            if isinstance(value, int):
                history[email_kind] = {
                    "unchanged_approvals": value,
                    "quality_checks": []
                }

        return history

    return {}


def save_history(history):

    with open(FILE_PATH, "w", encoding="utf-8") as file:
        json.dump(history, file, indent=4)


def record_approval(email_kind, sent_unchanged):

    history = load_history()

    if email_kind not in history:
        history[email_kind] = {
            "unchanged_approvals": 0,
            "quality_checks": []
        }

    if sent_unchanged:
        history[email_kind]["unchanged_approvals"] += 1
    else:
        history[email_kind]["unchanged_approvals"] = 0

    save_history(history)

    return history[email_kind]["unchanged_approvals"]


def record_quality_result(email_kind, quality_ok):

    history = load_history()

    if email_kind not in history:
        history[email_kind] = {
            "unchanged_approvals": 0,
            "quality_checks": []
        }

    history[email_kind]["quality_checks"].append(quality_ok)

    # Keep only the latest 5 quality checks
    history[email_kind]["quality_checks"] = (
        history[email_kind]["quality_checks"][-5:]
    )

    # If quality drops, reset unchanged approvals
    if not quality_ok:
        history[email_kind]["unchanged_approvals"] = 0

    save_history(history)


def can_auto_send(email_kind):

    history = load_history()

    category = history.get(email_kind, {})

    if not isinstance(category, dict):
        return False

    approvals = category.get("unchanged_approvals", 0)
    quality_checks = category.get("quality_checks", [])

    return (
        approvals >= 20
        and len(quality_checks) >= 5
        and all(quality_checks)
    )