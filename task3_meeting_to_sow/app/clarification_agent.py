
def generate_clarification_questions(requirements, answered_details=None):

    if answered_details is None:
        answered_details = []

    questions = []

    if (
        "Business profiles" in requirements
        and "Business profiles" not in answered_details
    ):
        questions.append(
            "How many business listings do you expect initially?"
        )

    if (
        "Membership plans" in requirements
        and "Membership plans" not in answered_details
    ):
        questions.append(
            "How many membership plans do you need?"
        )

    if (
        "Online payments" in requirements
        and "Online payments" not in answered_details
    ):
        questions.append(
            "Which payment gateway would you like to use?"
        )

    if "Business search" in requirements:
        questions.append(
            "Do you need any advanced search filters?"
        )

    if (
    "Admin dashboard" in requirements
    and "Admin dashboard" not in answered_details
    ):
        questions.append(
            "Which administrative activities should be available?"
        )

    if (
    "Email notifications" in requirements
    and "Email notifications" not in answered_details
    ):
        questions.append(
            "Which email notifications should customers receive?"
        )

    if "Mobile-friendly design" in requirements:
        questions.append(
            "Do you need any custom mobile website design requirements?"
        )

    if "Appointment booking" in requirements:
        questions.append(
            "What appointment durations and cancellation rules are required?"
        )

    if "SMS notifications" in requirements:
        questions.append(
            "Which SMS service provider should be used?"
        )

    if "Customer reviews and ratings" in requirements:
        questions.append(
            "Should business owners be able to respond to customer reviews?"
        )

    if "Android and iOS application" in requirements:
        questions.append(
            "Do you need any additional mobile application features?"
        )

    return questions