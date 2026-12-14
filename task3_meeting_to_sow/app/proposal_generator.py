
def generate_proposal(scope, estimation):

    proposal = f"""
PROJECT PROPOSAL
================

Project: {scope['project_name']}

1. Project Objectives
"""

    for objective in scope["objectives"]:
        proposal += f"- {objective}\n"

    proposal += "\n2. Included Requirements\n"

    for requirement in scope["included_requirements"]:
        proposal += f"- {requirement}\n"

    proposal += "\n3. Confirmed Client Decisions\n"

    for key, value in scope.get("confirmed_details", {}).items():
        proposal += f"- {key.replace('_', ' ').title()}: {value}\n"

    proposal += "\n4. Follow-up Changes\n"

    for requirement in scope.get("added_requirements", []):
        proposal += f"- NEW: {requirement}\n"

    for requirement in scope.get("removed_requirements", []):
        proposal += f"- REMOVED: {requirement}\n"

    proposal += "\n5. Development Tasks\n"

    for task in estimation["tasks"]:
        proposal += (
            f"- {task['task']}: "
            f"{task['estimated_hours']} hours\n"
        )

    proposal += (
        f"\nTotal Estimated Hours: "
        f"{estimation['total_estimated_hours']}\n"
    )

    proposal += "\n6. Pending Clarifications\n"

    for question in scope["pending_clarifications"]:
        proposal += f"- {question}\n"

    proposal += "\n7. Out of Scope\n"

    for item in scope["out_of_scope"]:
        proposal += f"- {item}\n"

    proposal += "\nThank you for considering our proposal.\n"

    return proposal