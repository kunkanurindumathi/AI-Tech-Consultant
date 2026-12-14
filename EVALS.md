# AI Tech Consultant – Evaluation
## 1. Testing Approach
The project uses Pytest to check important application behavior across its three components.
Tests are organized by task:
- `task1_knowledge_brain/tests/` – Knowledge Brain API tests.
- `task2_inbox_agent/tests/` – Email classification and approval tracker tests.
- `task3_meeting_to_sow/tests/` – Meeting requirement extraction, change tracking, task estimation, and proposal tests.
## 2. Task 1 – Knowledge Brain
Automated tests cover:
- API availability and health.
- Question submission through `/ask`.
- Required question validation.
- Generation error handling.
- Image-question submission through `/ask-with-image`.
- Invalid, empty, and oversized image handling.
- Image-answer generation and error handling.
Manual testing was also performed through the FastAPI Swagger interface. The expert workflow was tested for task creation, expert answers, and reuse of saved answers.
Additional checks confirmed that repeated pending questions reuse an existing task and repeated expert answers are not saved twice.
**Automated result: 10 tests passed.**
## 3. Task 2 – Inbox Agent
Automated tests cover:
- Email classification.
- Classification of all 50 sample emails.
- Category counts and specific email categories.
- Approval count thresholds.
- Quality-check behavior.
- Resetting approvals after an edited response.
An end-to-end run processed sample customer emails and demonstrated classification, knowledge retrieval, draft generation, human review, and simulated sending.
**Automated result: 10 tests passed.**
## 4. Task 3 – Meeting to Scope of Work
Automated tests cover:
- Requirement extraction.
- Follow-up requirement updates.
- Change tracking.
- Development effort estimation.
- Proposal generation.
- Empty and unknown requirements.
- Duplicate follow-up requirements.
An end-to-end run processed meeting transcripts and checked product capabilities through the Knowledge Brain API.
The proposal workflow also includes a human approval gate. Separate checks verified that YES is accepted and NO is rejected.
**Automated result: 10 tests passed.**
## 5. Test Execution and Results
Run all tests from the project root:
`python -m pytest -v`
Latest execution result on 14 December 2026:
- Task 1: 10 passed.
- Task 2: 10 passed.
- Task 3: 10 passed.
- **Total: 30 passed in 25.96 seconds.**
- Failed tests: 0.
The current automated test suite contains 10 tests per task. The assignment target of 20 tests per task has not yet been reached.
Additional standalone checks for duplicate expert tasks, duplicate expert answers, and proposal approval logic also passed. These checks are not included in the 30 Pytest tests.
## 6. Limitations and Future Evaluation
- The current evaluation does not establish production-level accuracy.
- A larger independent test dataset is needed to measure classification and answer quality.
- Model comparisons and detailed cost and latency measurements have not yet been completed.
- More edge cases and failure scenarios should be tested.
- Human approval and safety behavior should be evaluated before enabling real-world automation.
- Inbox email sending is simulated; real email delivery has not been implemented.
- Expert answers are stored separately from the ChromaDB documentation index and use basic word-overlap matching.
- The proposal approval gate records approval in the local workflow; it does not send proposals to clients.
