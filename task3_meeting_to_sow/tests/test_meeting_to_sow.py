from pathlib import Path
import sys

APP_DIR = Path(__file__).resolve().parent.parent / "app"
sys.path.insert(0, str(APP_DIR))

from requirement_extractor import extract_requirements
from task_estimator import estimate_tasks
from change_tracker import merge_followup_requirements, track_changes
from proposal_generator import generate_proposal


def test_requirement_extraction():
    transcript = """
    We need business profiles, member registration,
    membership plans, online payments and business search.
    """
    requirements = extract_requirements(transcript)

    assert "Business profiles" in requirements
    assert "Member registration" in requirements
    assert "Online payments" in requirements


def test_followup_adds_new_requirements():
    old = ["Business profiles", "Member registration"]
    followup = ["Appointment booking", "SMS notifications"]

    updated = merge_followup_requirements(old, followup, True)

    assert "Business profiles" in updated
    assert "Appointment booking" in updated
    assert "SMS notifications" in updated


def test_change_tracking():
    old = ["Business profiles", "Member registration"]
    new = ["Business profiles", "Appointment booking"]

    changes = track_changes(old, new)

    assert "Appointment booking" in changes["added"]
    assert "Member registration" in changes["removed"]
    assert "Business profiles" in changes["unchanged"]


def test_task_estimation():
    requirements = ["Business profiles", "Online payments"]

    result = estimate_tasks(requirements)

    assert result["total_estimated_hours"] == 20
    assert len(result["tasks"]) == 2





def test_proposal_generation():
    scope = {
        "project_name": "Business Directory",
        "objectives": ["Create a business directory"],
        "included_requirements": ["Business profiles"],
        "confirmed_details": {"payment_gateway": "Stripe"},
        "added_requirements": ["Appointment booking"],
        "removed_requirements": [],
        "pending_clarifications": [],
        "out_of_scope": []
    }

    estimation = {
        "tasks": [
            {"task": "Business profiles", "estimated_hours": 8}
        ],
        "total_estimated_hours": 8
    }

    proposal = generate_proposal(scope, estimation)

    assert "Business Directory" in proposal
    assert "Stripe" in proposal
    assert "Appointment booking" in proposal
    assert "Total Estimated Hours: 8" in proposal