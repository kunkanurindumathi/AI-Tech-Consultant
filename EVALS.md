\# AI Tech Consultant – Evaluation



\## 1. Testing Approach



The project uses Pytest to check important application behavior across its three components.



Tests are organized by task:



\- `task1\_knowledge\_brain/tests/` – Knowledge Brain API tests.

\- `task2\_inbox\_agent/tests/` – Email classification and approval tracker tests.

\- `task3\_meeting\_to\_sow/tests/` – Meeting requirement extraction, change tracking, task estimation, and proposal tests.



\## 2. Task 1 – Knowledge Brain



The Knowledge Brain was manually tested using customer questions through its API.



Checks performed:

\- API availability and health.

\- Question submission through `/ask`.

\- Retrieval of relevant documentation.

\- Generation of answers using retrieved context.

\- Image-question submission through `/ask-with-image`.



The API was also tested using the FastAPI Swagger interface.



\## 3. Task 2 – Inbox Agent



Automated tests cover:

\- Email classification.

\- Approval tracking.

\- Approval count thresholds.

\- Quality-check behavior.

\- Resetting approvals after an edited response.



An end-to-end run processed sample customer emails and demonstrated classification, knowledge retrieval, draft generation, human review, and simulated sending.



\## 4. Task 3 – Meeting to Scope of Work



Automated tests cover:

\- Requirement extraction.

\- Follow-up requirement updates.

\- Change tracking.

\- Development effort estimation.

\- Proposal generation.



An end-to-end run processed meeting transcripts and checked product capabilities through the Knowledge Brain API.



\## 5. Test Execution



Run all available tests from the project root:



`python -m pytest task1\_knowledge\_brain/tests task2\_inbox\_agent/tests task3\_meeting\_to\_sow/tests -v`



Record the actual test results before submission.



\## 6. Limitations and Future Evaluation



\- The current evaluation does not establish production-level accuracy.

\- A larger independent test dataset is needed to measure classification and answer quality.

\- Model comparisons and detailed cost and latency measurements have not yet been completed.

\- More edge cases and failure scenarios should be tested.

\- Human approval and safety behavior should be evaluated before enabling real-world automation.

