# AI Tech Consultant

## Project Overview

AI Tech Consultant is a Python-based AI system with three connected components.

1. **Task 1 – Knowledge Brain:** Scrapes Brilliant Directories documentation, processes articles, creates embeddings, and answers customer questions using a FastAPI service.
2. **Task 2 – Inbox Agent:** Reads sample customer emails, classifies them, retrieves answers from the Knowledge Brain, generates reply drafts, and supports human review and simulated sending.
3. **Task 3 – Meeting to Scope of Work:** Extracts meeting requirements, checks product capabilities through the Knowledge Brain API, tracks changes, estimates development effort, and generates a client proposal.

Task 2 and Task 3 communicate with Task 1 through its API.

## Technology Stack

- Python
- FastAPI
- Anthropic Claude API
- Sentence Transformers
- ChromaDB
- Beautiful Soup
- Requests and HTTPX
- Pytest

## Project Structure

```text
AI-Tech-Consultant/
|-- task1_knowledge_brain/
|   |-- app/
|   |-- data/
|   |-- tests/
|-- task2_inbox_agent/
|   |-- app/
|   |-- data/
|   |-- tests/
|-- task3_meeting_to_sow/
|   |-- app/
|   |-- data/
|   |-- tests/
|-- requirements.txt
|-- README.md
|-- DESIGN.md
|-- EVALS.md
|-- AI_LOG.md
|-- .gitignore
```

## Setup

1. Install Python 3.12 or compatible version.
2. Create and activate a virtual environment:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

3. Install dependencies:

```powershell
python -m pip install -r requirements.txt
```

4. Create a `.env` file in the project root:

```text
ANTHROPIC_API_KEY=your_api_key
ANTHROPIC_MODEL=claude-sonnet-5-5
```

Never commit your API key.

## Running the Project

### Task 1 – Knowledge Brain

Run the knowledge pipeline:

```powershell
python task1_knowledge_brain/app/run_pipeline.py
```

Start the API:

```powershell
python -m uvicorn main:app --app-dir task1_knowledge_brain/app --host 127.0.0.1 --port 8000
```

Open http://127.0.0.1:8000/docs

### Expert Knowledge Workflow

The API also supports expert review when documentation is unavailable:

- `POST /expert-tasks` – Create an expert task.
- `GET /expert-tasks` – View expert tasks.
- `POST /expert-tasks/{task_id}/answer` – Submit an expert answer.

These endpoints are available in the FastAPI Swagger documentation.

### Task 2 – Inbox Agent

Keep Task 1 API running in another terminal.

```powershell
python task2_inbox_agent/app/inbox_agent.py
```

### Task 3 – Meeting to Scope of Work

Keep Task 1 API running.

```powershell
python task3_meeting_to_sow/app/main.py
```

## Running Tests

```powershell
python -m pytest task1_knowledge_brain/tests task2_inbox_agent/tests task3_meeting_to_sow/tests -v
```

## Important Notes

- Task 2 is implemented in Python.
- Email sending is simulated; no real emails are sent.
- Task 1 API must be running for Task 2 and Task 3 integrations.
- ChromaDB is generated locally and excluded from Git.
- An Anthropic API key is required.
- Daily knowledge freshness is configured through Windows Task Scheduler in the development environment.