import json
from pathlib import Path
from datetime import datetime


def send_email(email, reply):

    file_path = (
        Path(__file__).resolve().parent.parent
        / "data"
        / "sent_emails.json"
    )

    sent_record = {
        "email_id": email["id"],
        "customer": email["customer"],
        "subject": email["subject"],
        "reply": reply,
        "sent_at": datetime.now().isoformat(),
        "status": "simulated_sent"
    }

    if file_path.exists():
        with open(file_path, "r", encoding="utf-8") as file:
            sent_emails = json.load(file)
    else:
        sent_emails = []

    sent_emails.append(sent_record)

    with open(file_path, "w", encoding="utf-8") as file:
        json.dump(sent_emails, file, indent=4)

    print("Email recorded as sent (simulation only).")

    return sent_record