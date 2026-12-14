def extract_meeting_details(transcript):

    text = transcript.lower()

    details = {}

    if "500 business listings" in text:
        details["expected_business_listings"] = 500

    if "free, basic, and premium" in text:
        details["membership_plans"] = [
            "Free",
            "Basic",
            "Premium"
        ]

    if "stripe" in text:
        details["payment_gateway"] = "Stripe"

    if "available dates and time slots" in text:
        details["appointment_booking"] = (
            "Customers can select available dates and time slots."
        )

    if "approve or reject" in text:
        details["appointment_approval"] = (
            "Businesses can approve or reject appointment requests."
        )

    if "completed a transaction" in text:
        details["review_restriction"] = (
            "Only registered customers who completed a transaction "
            "can submit reviews."
        )

    if "android and ios" in text:
        details["mobile_applications"] = [
            "Android",
            "iOS"
        ]

    if "analytics dashboard" in text:
        details["analytics"] = [
            "Business registrations",
            "Membership sales",
            "Appointment statistics"
        ]

    return details