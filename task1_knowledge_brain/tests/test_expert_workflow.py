import sys
from pathlib import Path
APP_DIR = Path(__file__).resolve().parents[1] / "app"
sys.path.insert(0, str(APP_DIR))
import expert_workflow as ew
def setup_storage(tmp_path, monkeypatch):
    monkeypatch.setattr(ew, "DATA_DIR", tmp_path)
    monkeypatch.setattr(ew, "TASKS_FILE", tmp_path / "tasks.json")
    monkeypatch.setattr(ew, "KNOWLEDGE_FILE", tmp_path / "knowledge.json")
def test_new_expert_task_is_pending(tmp_path, monkeypatch):
    setup_storage(tmp_path, monkeypatch)
    task = ew.create_expert_task("How do reminders work?")
    assert task["status"] == "pending"
    assert task["expert_answer"] is None
def test_new_expert_task_has_unique_id(tmp_path, monkeypatch):
    setup_storage(tmp_path, monkeypatch)
    first = ew.create_expert_task("Question one")
    second = ew.create_expert_task("Question two")
    assert first["id"] != second["id"]
def test_duplicate_pending_task_is_reused(tmp_path, monkeypatch):
    setup_storage(tmp_path, monkeypatch)
    first = ew.create_expert_task("How do reminders work?")
    second = ew.create_expert_task(" HOW DO REMINDERS WORK? ")
    assert first["id"] == second["id"]
    assert len(ew.get_expert_tasks()) == 1
def test_different_questions_create_separate_tasks(tmp_path, monkeypatch):
    setup_storage(tmp_path, monkeypatch)
    ew.create_expert_task("Question one")
    ew.create_expert_task("Question two")
    assert len(ew.get_expert_tasks()) == 2
def test_expert_answer_updates_task(tmp_path, monkeypatch):
    setup_storage(tmp_path, monkeypatch)
    task = ew.create_expert_task("How do reminders work?")
    result = ew.answer_expert_task(task["id"], "Use notification settings.")
    assert result["status"] == "answered"
    assert result["expert_answer"] == "Use notification settings."
def test_unknown_task_id_returns_none(tmp_path, monkeypatch):
    setup_storage(tmp_path, monkeypatch)
    assert ew.answer_expert_task("missing-id", "An answer") is None
def test_answered_task_is_not_overwritten(tmp_path, monkeypatch):
    setup_storage(tmp_path, monkeypatch)
    task = ew.create_expert_task("Question")
    ew.answer_expert_task(task["id"], "First answer")
    result = ew.answer_expert_task(task["id"], "Second answer")
    assert result["expert_answer"] == "First answer"
def test_expert_answer_is_saved_as_knowledge(tmp_path, monkeypatch):
    setup_storage(tmp_path, monkeypatch)
    task = ew.create_expert_task("How do reminders work?")
    ew.answer_expert_task(task["id"], "Use notification settings.")
    knowledge = ew.load_json(ew.KNOWLEDGE_FILE)
    assert len(knowledge) == 1
    assert knowledge[0]["answer"] == "Use notification settings."
def test_expert_knowledge_can_be_searched(tmp_path, monkeypatch):
    setup_storage(tmp_path, monkeypatch)
    task = ew.create_expert_task("How do membership reminders work?")
    ew.answer_expert_task(task["id"], "Configure membership notification settings.")
    results = ew.search_expert_knowledge("membership reminders")
    assert len(results) == 1
def test_expert_search_returns_no_unrelated_match(tmp_path, monkeypatch):
    setup_storage(tmp_path, monkeypatch)
    task = ew.create_expert_task("How do membership reminders work?")
    ew.answer_expert_task(task["id"], "Configure membership notification settings.")
    results = ew.search_expert_knowledge("unrelated topic")
    assert results == []
