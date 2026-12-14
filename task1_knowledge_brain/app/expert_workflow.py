import json
import uuid
from datetime import datetime, timezone
from pathlib import Path
DATA_DIR = Path(__file__).resolve().parent.parent / "data"
TASKS_FILE = DATA_DIR / "expert_tasks.json"
KNOWLEDGE_FILE = DATA_DIR / "expert_knowledge.json"
def load_json(path):
    if not path.exists():
        return []
    with open(path, "r", encoding="utf-8") as file:
        return json.load(file)
def save_json(path, data):
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    with open(path, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4)
def create_expert_task(question):
    tasks = load_json(TASKS_FILE)
    normalized = question.strip().casefold()
    for task in tasks:
        existing = task.get("question", "").strip().casefold()
        if task.get("status") == "pending" and existing == normalized:
            return task
    task = {
        "id": str(uuid.uuid4()),
        "question": question,
        "status": "pending",
        "created_at": datetime.now(timezone.utc).isoformat(),
        "expert_answer": None
    }
    tasks.append(task)
    save_json(TASKS_FILE, tasks)
    return task
def get_expert_tasks():
    return load_json(TASKS_FILE)
def answer_expert_task(task_id, answer):
    tasks = load_json(TASKS_FILE)
    for task in tasks:
        if task["id"] == task_id:
            if task["status"] == "answered":
                return task
            task["status"] = "answered"
            task["expert_answer"] = answer
            task["answered_at"] = datetime.now(timezone.utc).isoformat()
            knowledge = load_json(KNOWLEDGE_FILE)
            normalized_question = task["question"].strip().casefold()
            normalized_answer = answer.strip().casefold()
            exists = any(
                item["question"].strip().casefold() == normalized_question
                and item["answer"].strip().casefold() == normalized_answer
                for item in knowledge
            )
            if not exists:
                knowledge.append({
                    "question": task["question"],
                    "answer": answer
                })
            save_json(TASKS_FILE, tasks)
            save_json(KNOWLEDGE_FILE, knowledge)
            return task
    return None
def search_expert_knowledge(question):
    knowledge = load_json(KNOWLEDGE_FILE)
    question_words = {
        word.lower().strip(".,?!")
        for word in question.split()
        if len(word) >= 4
    }
    matches = []
    for item in knowledge:
        text = item["question"] + " " + item["answer"]
        words = {
            word.lower().strip(".,?!")
            for word in text.split()
            if len(word) >= 4
        }
        if question_words.intersection(words):
            matches.append(item)
    return matches[:3]
