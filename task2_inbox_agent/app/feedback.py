import json
from pathlib import Path
from datetime import datetime

from approval_tracker import record_quality_result


def save_feedback(email_id, original_draft, edited_reply, email_kind):

    file_path = (
        Path(__file__).resolve().parent.parent
        / "data"
        / "feedback.json"
    )

    feedback = {
        "email_id": email_id,
        "email_kind": email_kind,
        "original_draft": original_draft,
        "edited_reply": edited_reply,
        "timestamp": datetime.now().isoformat()
    }

    if file_path.exists():
        with open(file_path, "r", encoding="utf-8") as file:
            feedback_data = json.load(file)
    else:
        feedback_data = []

    feedback_data.append(feedback)

    with open(file_path, "w", encoding="utf-8") as file:
        json.dump(feedback_data, file, indent=4)

    # An edited draft indicates that correction was needed.
    record_quality_result(email_kind, False)

    print("Feedback saved successfully!")