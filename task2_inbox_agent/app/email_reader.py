import json
from pathlib import Path


def read_emails():

    file_path = Path(__file__).resolve().parent.parent / "data" / "customer_emails.json"

    with open(file_path, "r", encoding="utf-8") as file:
        emails = json.load(file)

    return emails


if __name__ == "__main__":

    emails = read_emails()

    print("Total emails:", len(emails))

    for email in emails[:3]:
        print(email)