def extract_requirements(transcript):

    requirements = []

    requirement_keywords = {
        "Business profiles": ["business name", "business profile", "business listings"],
        "Member registration": ["register", "registration"],
        "Membership plans": ["membership plans", "paid membership"],
        "Online payments": ["online payments", "pay for their membership"],
        "Business search": ["search businesses", "search functionality"],
        "Admin dashboard": ["admin dashboard", "manage listings"],
        "Email notifications": ["email notifications", "payment notifications"],
        "Mobile-friendly design": ["mobile phones", "mobile-friendly website"],
        "Appointment booking": ["book appointments", "appointment booking"],
        "Appointment management": ["appointment schedules", "available dates and times", "available dates and time slots"],
        "SMS notifications": ["sms notifications", "sms confirmations", "sms messages"],
        "Customer reviews and ratings": ["rate businesses", "write reviews", "submit reviews"],
        "Android and iOS application": ["android and ios application", "mobile application"],
        "Analytics dashboard": ["analytics dashboard", "appointment statistics"]
    }

    transcript = transcript.lower()

    for requirement, keywords in requirement_keywords.items():

        for keyword in keywords:

            if keyword in transcript:
                requirements.append(requirement)
                break

    return requirements