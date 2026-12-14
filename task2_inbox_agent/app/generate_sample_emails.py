import json
from pathlib import Path


email_templates = [
    ("Logo and Branding", "How can I change my website logo?", "I want to replace my current logo with a new image. Please guide me."),
    ("Logo and Branding", "My website logo is not displaying", "I uploaded a logo, but it is not appearing on my website. How can I fix this?"),
    ("Logo and Branding", "Can I use a text logo?", "I do not have a logo image. Can I display my website name as a text logo?"),
    ("Logo and Branding", "How do I resize my logo?", "My uploaded logo looks too large. How can I adjust its size?"),
    ("Logo and Branding", "How can I remove my old logo?", "I want to remove my existing website logo. Where can I do this?"),

    ("Website Design", "How can I change website colors?", "I want to customize the colors used on my website. Please explain the steps."),
    ("Website Design", "How do I change website fonts?", "I would like to use different fonts on my website. Where are the settings?"),
    ("Website Design", "How can I customize my homepage?", "I want to change the appearance and layout of my homepage. Please help."),
    ("Website Design", "My website design looks different", "Some parts of my website have a different appearance than expected. What should I check?"),
    ("Website Design", "How can I change the website background?", "I want to update the background appearance of my website. Please guide me."),

    ("Membership", "How can I add a new member?", "I want to add a new member to my directory. Please explain how."),
    ("Membership", "How do I edit member details?", "I need to update the information of an existing member. Where can I do this?"),
    ("Membership", "How can I remove a member?", "Please explain how to remove a member from my directory."),
    ("Membership", "How can members register?", "I want visitors to register as members on my website. How can I configure this?"),
    ("Membership", "A member cannot log in", "One of my members is unable to access their account. What should I check?"),

    ("Payments", "How can I configure payment settings?", "I want to review the payment configuration for my website. Please guide me."),
    ("Payments", "A customer reports a payment issue", "A customer says their payment did not complete. How can I investigate this?"),
    ("Payments", "How can I update payment details?", "I need to review or update my payment-related settings. Where should I look?"),
    ("Payments", "Where can I view payment records?", "I want to find records of payments made through my website. Please help."),
    ("Payments", "How do I manage membership payments?", "I want to understand how membership payments are managed on my website."),

    ("Domain and Website", "How can I connect my domain?", "I purchased a domain and want to use it with my website. What steps are required?"),
    ("Domain and Website", "My website is not loading", "Visitors are reporting that my website is not opening. How can I troubleshoot this?"),
    ("Domain and Website", "How can I update website information?", "I need to change some basic information about my website. Where can I do that?"),
    ("Domain and Website", "How can I check website settings?", "I want to review the main configuration options for my website."),
    ("Domain and Website", "My domain is showing an error", "My domain is displaying an error when visitors open it. Please help me investigate."),

    ("Email Settings", "How can I configure email settings?", "I want to review the email settings available in my website dashboard."),
    ("Email Settings", "Customers are not receiving emails", "Some customers say they are not receiving emails from my website. What should I check?"),
    ("Email Settings", "How can I update notification emails?", "I want to review which email notifications are sent by my website."),
    ("Email Settings", "How do I change my contact email?", "I need to update the email address used for website communication."),
    ("Email Settings", "An email notification is missing", "I expected an email notification, but it was not received. Can you help?"),

    ("Search and Directory", "How can I customize directory search?", "I want to understand how to configure the search options on my directory website."),
    ("Search and Directory", "A business is missing from search results", "A business profile is not appearing when I search for it. What should I check?"),
    ("Search and Directory", "How can I add business categories?", "I want to organize listings using business categories. Please guide me."),
    ("Search and Directory", "How can I update a business listing?", "I need to change the details displayed in a business listing."),
    ("Search and Directory", "Search results are not as expected", "The directory search is returning unexpected results. How can I investigate?"),

    ("Forms and Content", "How can I edit a contact form?", "I want to review and customize the contact form on my website."),
    ("Forms and Content", "How can I add a page?", "I want to create an additional page for my website. Please explain how."),
    ("Forms and Content", "How do I update website text?", "I need to change some text displayed on my website. Where can I edit it?"),
    ("Forms and Content", "How can I add images to a page?", "I want to display images on one of my website pages. Please guide me."),
    ("Forms and Content", "A website page is displaying incorrectly", "One of my website pages does not look correct. What should I investigate?"),

    ("Mobile Website", "My website looks different on mobile", "The website layout looks different on my phone. How can I check the mobile design?"),
    ("Mobile Website", "How can I preview the mobile layout?", "I want to see how my website appears on mobile devices."),
    ("Mobile Website", "Images are not displaying properly on mobile", "Some images look incorrect when I open my website on a phone."),
    ("Mobile Website", "The mobile menu is not working", "Visitors are having trouble using the menu on mobile devices. Please help."),
    ("Mobile Website", "How can I improve mobile appearance?", "I want my website to look better on phones and tablets. What settings are available?"),

    ("Technical Support", "I am getting an error in my dashboard", "An unexpected error appears when I use my website dashboard. How can I troubleshoot it?"),
    ("Technical Support", "A website feature is not working", "One of the features on my website is not behaving as expected. Please help."),
    ("Technical Support", "I cannot save my changes", "I update a setting, but my changes are not being saved. What should I check?"),
    ("Technical Support", "My website is loading slowly", "My website takes a long time to load. How can I investigate the problem?"),
    ("Technical Support", "I need help with website settings", "I am unsure which settings control a particular part of my website. Can you guide me?")
]


emails = []

for index, (category, subject, body) in enumerate(email_templates, start=1):
    emails.append({
        "id": index,
        "customer": f"Customer {index}",
        "category": category,
        "subject": subject,
        "body": body
    })


output_file = (
    Path(__file__).resolve().parent.parent
    / "data"
    / "customer_emails.json"
)

with open(output_file, "w", encoding="utf-8") as file:
    json.dump(emails, file, indent=4)

print("Generated emails:", len(emails))
print("Saved to:", output_file)