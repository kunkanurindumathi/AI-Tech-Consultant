from approval_tracker import record_quality_result
from email_reader import read_emails
from knowledge_client import get_knowledge_answer
from email_drafter import draft_email
from email_classifier import classify_email
from feedback import save_feedback
from email_sender import send_email
from approval_tracker import record_approval, can_auto_send


def run_inbox_agent():

    emails = read_emails()[:3]

    for email in emails:

        print("\n" + "=" * 50)
        print("Customer:", email["customer"])
        print("Subject:", email["subject"])

        email_kind = classify_email(email)
        print("Category:", email_kind)

        try:
            knowledge_result = get_knowledge_answer(
                email["subject"] + "\n" + email["body"]
            )

            draft = draft_email(email, knowledge_result)

        except Exception as error:
            print("Could not generate draft:", error)
            continue

        sources = knowledge_result.get("sources", [])

        print("\nGenerated Email Draft:\n")
        print(draft)

        # Auto-send only when documentation sources exist
        # and 20 unchanged approvals have already been recorded.
        if sources and can_auto_send(email_kind):

            print("\nAuto-send threshold reached.")
            send_email(email, draft)

            

            print("Email automatically sent (simulation).")
            continue

        if not sources:
            print("\nHuman review required: no documentation sources found.")

        choice = input(
            "\nChoose: yes / edit / skip: "
        ).strip().lower()

        if choice == "yes" and sources:

            send_email(email, draft)

            count = record_approval(
                email_kind,
                sent_unchanged=True
            )

            record_quality_result(email_kind, True)

            print("Unchanged approvals:", count)

        elif choice == "yes" and not sources:

            print("Cannot send automatically. Please edit or skip.")

            record_approval(email_kind, False)

        elif choice == "edit":

            edited_reply = input(
                "\nEnter your corrected reply:\n"
            )

            save_feedback(
                email["id"],
                draft,
                edited_reply,
                email_kind
            )

            record_approval(email_kind, False)

            send_choice = input(
                "Send the edited reply? (yes/no): "
            ).strip().lower()

            if send_choice == "yes":
                send_email(email, edited_reply)

        else:

            record_approval(email_kind, False)
            print("Draft skipped.")


if __name__ == "__main__":
    run_inbox_agent()