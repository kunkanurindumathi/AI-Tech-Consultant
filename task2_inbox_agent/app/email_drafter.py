
def draft_email(email, knowledge_result):

    customer_name = email["customer"]
    question = email["body"]
    answer = knowledge_result["answer"]
    sources = knowledge_result["sources"]

    if not sources:
        reply = (
            f"Hello {customer_name},\n\n"
            "Thank you for contacting us.\n\n"
            "I could not find enough information in our documentation "
            "to answer your question accurately. "
            "Our support team will review your request.\n\n"
            "Best regards,\n"
            "Support Team"
        )

    else:
        source_links = "\n".join(
            source["url"] for source in sources
        )

        reply = (
            f"Hello {customer_name},\n\n"
            "Thank you for contacting us.\n\n"
            f"{answer}\n\n"
            f"Helpful documentation:\n{source_links}\n\n"
            "Please let us know if you need further assistance.\n\n"
            "Best regards,\n"
            "Support Team"
        )

    return reply