
def classify_email(email):

    if email.get("category"):
        return email["category"].lower().replace(" ", "_")

    text = (
        email["subject"] + " " + email["body"]
    ).lower()

    if "logo" in text or "branding" in text:
        return "logo_and_branding"

    elif "design" in text or "color" in text or "font" in text:
        return "website_design"

    elif "member" in text or "membership" in text:
        return "membership"

    elif "payment" in text or "billing" in text:
        return "payments"

    elif "domain" in text or "website is not loading" in text:
        return "domain_and_website"

    elif "email" in text or "notification" in text:
        return "email_settings"

    elif "search" in text or "listing" in text or "category" in text:
        return "search_and_directory"

    elif "form" in text or "page" in text or "content" in text:
        return "forms_and_content"

    elif "mobile" in text or "phone" in text:
        return "mobile_website"

    elif "error" in text or "not working" in text or "issue" in text:
        return "technical_support"

    else:
        return "other"