from pathlib import Path
import sys
APP_DIR = Path(__file__).resolve().parents[1] / "app"
sys.path.insert(0, str(APP_DIR))
from requirement_extractor import extract_requirements
from task_estimator import estimate_tasks
from change_tracker import merge_followup_requirements, track_changes
from proposal_generator import generate_proposal
def test_extract_business_profile_requirement():
    result = extract_requirements("We need business profiles for every company.")
    assert "Business profiles" in result
def test_extract_membership_plan_requirement():
    result = extract_requirements("Customers should have paid membership plans.")
    assert "Membership plans" in result
def test_extract_mobile_design_requirement():
    result = extract_requirements("The website must work on mobile phones.")
    assert "Mobile-friendly design" in result
def test_extract_appointment_requirement():
    result = extract_requirements("Customers need appointment booking.")
    assert "Appointment booking" in result
def test_unrecognized_transcript_returns_empty_list():
    result = extract_requirements("We discussed the project timeline.")
    assert result == []
def test_known_requirement_has_expected_estimate():
    result = estimate_tasks(["Business profiles"])
    assert result["tasks"][0]["estimated_hours"] == 8
    assert result["total_estimated_hours"] == 8
def test_known_and_unknown_estimates_are_added():
    result = estimate_tasks(["Business profiles", "Custom feature"])
    assert result["total_estimated_hours"] == 12
def test_followup_can_replace_previous_requirements():
    result = merge_followup_requirements(
        ["Business profiles"],
        ["Appointment booking"],
        False
    )
    assert result == ["Appointment booking"]
def test_unchanged_requirements_are_tracked():
    result = track_changes(
        ["Business profiles", "Online payments"],
        ["Business profiles", "Online payments"]
    )
    assert result["added"] == []
    assert result["removed"] == []
    assert len(result["unchanged"]) == 2
def test_proposal_includes_clarifications_and_out_of_scope():
    scope = {
        "project_name": "Test Project",
        "objectives": ["Build a directory"],
        "included_requirements": ["Business profiles"],
        "confirmed_details": {},
        "added_requirements": [],
        "removed_requirements": [],
        "pending_clarifications": ["Confirm payment provider"],
        "out_of_scope": ["Native mobile application"]
    }
    estimation = {
        "tasks": [{"task": "Business profiles", "estimated_hours": 8}],
        "total_estimated_hours": 8
    }
    proposal = generate_proposal(scope, estimation)
    assert "Confirm payment provider" in proposal
    assert "Native mobile application" in proposal
