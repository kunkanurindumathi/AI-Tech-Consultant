def generate_scope(requirements, clarification_questions):

    scope = {
        "project_name": "Business Directory Website",

        "objectives": [
            "Build a business directory website",
            "Allow visitors to find local businesses",
            "Allow businesses to manage their profiles"
        ],

        "included_requirements": requirements,

        "pending_clarifications": clarification_questions,

        "out_of_scope": [
            "Third-party custom integrations not yet approved",
            "Features not discussed during the meeting"
        ]
    }

    return scope


if __name__ == "__main__":

    requirements = [
        "Business profiles",
        "Member registration",
        "Membership plans",
        "Online payments"
    ]

    questions = [
        "Which payment gateway would you like to use?"
    ]

    result = generate_scope(requirements, questions)

    print("Generated Scope of Work:")
    print(result)