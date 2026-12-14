# AI Tech Consultant
## Overview
A Python-based AI system containing three connected applications:
1. **Knowledge Brain:** Collects Brilliant Directories documentation, creates searchable embeddings, and answers questions through FastAPI. Unknown questions can be sent for expert review.
2. **Inbox Agent:** Classifies customer emails, retrieves knowledge, drafts replies, and supports human approval. Email sending is simulated.
3. **Meeting to Scope of Work:** Extracts meeting requirements, checks product capabilities, tracks changes, estimates effort, and generates proposals.
## Technology
Python 3.12, FastAPI, Anthropic Claude, Sentence Transformers, ChromaDB, Beautiful Soup, and Pytest.
## Setup
Run from the project root:
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```
Create a root `.env` file:
```text
ANTHROPIC_API_KEY=your_api_key
ANTHROPIC_MODEL=claude-sonnet-5-5
```
Never commit your API key.
## Run the Applications
**1. Task 1 – Knowledge Brain**
Run the data pipeline:
```powershell
python task1_knowledge_brain/app/run_pipeline.py
```
Start the API in a separate terminal:
```powershell
python -m uvicorn main:app --app-dir task1_knowledge_brain/app --host 127.0.0.1 --port 8000
```
API documentation: http://127.0.0.1:8000/docs
**2. Task 2 – Inbox Agent**
Keep Task 1 API running:
```powershell
python task2_inbox_agent/app/inbox_agent.py
```
**3. Task 3 – Meeting to Scope of Work**
Keep Task 1 API running:
```powershell
python task3_meeting_to_sow/app/main.py
```
## Run Tests
```powershell
python -m pytest task1_knowledge_brain/tests task2_inbox_agent/tests task3_meeting_to_sow/tests -v
```
Latest verified result: 60 tests passed.
## Notes
- Task 1 API is required by Task 2 and Task 3.
- Email sending is simulated; no real emails are sent.
- An Anthropic API key is required for AI responses.
- ChromaDB data is generated locally and excluded from Git.
- Daily knowledge freshness is configured using Windows Task Scheduler in the development environment.
- See `DESIGN.md`, `EVALS.md`, and `AI_LOG.md` for architecture, evaluation, and development details.
