from product_capability_checker import check_product_capability
from transcript_reader import read_transcript
from requirement_extractor import extract_requirements
from clarification_agent import generate_clarification_questions
from scope_generator import generate_scope
from task_estimator import estimate_tasks
from proposal_generator import generate_proposal
from change_tracker import merge_followup_requirements, track_changes
from meeting_details import extract_meeting_details


def run_meeting_to_sow():

    # Read all three meetings
    meeting1 = read_transcript("meeting1.txt")
    meeting2 = read_transcript("meeting2.txt")
    meeting3 = read_transcript("meeting3.txt")

    # Extract requirements
    old_requirements = extract_requirements(meeting1)
    followup_requirements = extract_requirements(meeting2)
    final_requirements = extract_requirements(meeting3)

    # Combine follow-up requirements
    all_followup_requirements = (
        followup_requirements + final_requirements
    )

    # Preserve original requirements
    updated_requirements = merge_followup_requirements(
        old_requirements,
        all_followup_requirements,
        keep_previous=True
    )

    # Check whether existing product features support the requirements
    capability_results = check_product_capability(updated_requirements)

    # Compare original and updated requirements
    changes = track_changes(
        old_requirements,
        updated_requirements
    )

    # Generate clarification questions
    answered_details = [
    "Business profiles",
    "Membership plans",
    "Online payments",
    "Admin dashboard",
    "Email notifications"
    ]

    questions = generate_clarification_questions(
        updated_requirements,
        answered_details
    )

    # Generate updated scope
    scope = generate_scope(
        updated_requirements,
        questions
    )
    confirmed_details = extract_meeting_details(meeting3)
    scope["confirmed_details"] = confirmed_details

    scope["added_requirements"] = changes["added"]
    scope["removed_requirements"] = changes["removed"]

    # Estimate tasks
    estimation = estimate_tasks(updated_requirements)

    # Generate proposal
    proposal = generate_proposal(scope, estimation)

    # Display change report
    print("\n" + "=" * 50)
    print("FINAL MEETING CHANGE REPORT")
    print("=" * 50)

    print("\nAdded Requirements:")
    for item in changes["added"]:
        print("-", item)

    print("\nRemoved Requirements:")
    for item in changes["removed"]:
        print("-", item)

    print("\nUnchanged Requirements:")
    for item in changes["unchanged"]:
        print("-", item)

    print("\nTotal Updated Requirements:", len(updated_requirements))
    print("\n" + "=" * 50)
    print("PRODUCT CAPABILITY CHECK")
    print("=" * 50)

    for result in capability_results:
        print("\nRequirement:", result["requirement"])
        print("Status:", result["status"])
        print("Answer:", result["answer"])

    print("\n" + "=" * 50)
    print("FINAL CLIENT PROPOSAL")
    print("=" * 50)

    print(proposal)


if __name__ == "__main__":
    run_meeting_to_sow()