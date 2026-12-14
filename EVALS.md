# AI Tech Consultant – Evaluation
## 1. Testing Approach
The project uses Pytest to check application behavior across its three components.
Tests are organized by task:
- `task1_knowledge_brain/tests/` – Knowledge Brain API and expert workflow tests.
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
- Expert task creation and unique IDs.
- Reuse of duplicate pending tasks.
- Handling of different questions.
- Expert answers, saved knowledge, and knowledge search.
- Unknown task IDs and prevention of overwriting answered tasks.
Manual testing was also performed through the FastAPI Swagger interface.
**Automated result: 20 tests passed.**
## 3. Task 2 – Inbox Agent
Automated tests cover:
- Email classification.
- Classification of all 50 sample emails.
- Category counts and specific email categories.
- Approval count thresholds.
- Quality-check behavior.
- Resetting approvals after an edited response.
- Classification of additional email categories.
- Separate approval counts for different categories.
- Keeping only the latest five quality checks.
- Migration of older approval history.
An end-to-end run processed sample customer emails and demonstrated classification, knowledge retrieval, draft generation, human review, and simulated sending.
**Automated result: 20 tests passed.**
## 4. Task 3 – Meeting to Scope of Work
Automated tests cover:
- Requirement extraction.
- Follow-up requirement updates.
- Change tracking.
- Development effort estimation.
- Proposal generation.
- Empty and unknown requirements.
- Duplicate follow-up requirements.
- Extraction of business profile, membership plan, mobile design, and appointment requirements.
- Estimation of known and unknown requirements.
- Replacement and tracking of follow-up requirements.
- Proposal inclusion of clarifications and out-of-scope items.
An end-to-end run processed meeting transcripts and checked product capabilities through the Knowledge Brain API.
The proposal workflow also includes a human approval gate.
**Automated result: 20 tests passed.**
## 5. Test Execution and Results
Run all tests from the project root:
`python -m pytest task1_knowledge_brain/tests task2_inbox_agent/tests task3_meeting_to_sow/tests -v`
Latest execution result on 14 December 2026:
- Task 1: 20 passed.
- Task 2: 20 passed.
- Task 3: 20 passed.
- **Total: 60 passed in 34.00 seconds.**
- Failed tests: 0.
The automated test target of at least 20 tests per task has been achieved.
## 6. Limitations and Future Evaluation
- The current evaluation does not establish production-level accuracy.
- A larger independent test dataset is needed to measure classification and answer quality.
- Model comparisons and detailed cost and latency measurements have not yet been completed.
- Human approval and safety behavior should be evaluated before enabling real-world automation.
- Inbox email sending is simulated; real email delivery has not been implemented.
- Expert answers are stored separately from the ChromaDB documentation index and use basic word-overlap matching.
- The proposal approval gate records approval in the local workflow; it does not send proposals to clients.
## Model Comparison: Claude Sonnet 5.5 vs Claude Haiku 5.5
### Method
- Compared two models using the same three customer questions.
- Used the same retrieved knowledge articles and system instructions.
- Each model answered all three questions once.
- Maximum output was set to 1,000 tokens.
- Recorded response time, input/output tokens, and estimated API usage cost.
### Results
| Metric | Sonnet 5.5 | Haiku 5.5 |
|---|---:|---:|
| Successful calls | 3/3 | 3/3 |
| Average response time | 5.29 sec | 3.05 sec |
| Total output tokens | 2,085 | 1,927 |
| Estimated API usage cost | $0.026686 | $0.0012553 |
Haiku was approximately 42.3% faster and had approximately 95.3% lower estimated API usage cost in this test.
### Response Quality Observations
- Logo question: both models provided useful instructions. Sonnet included additional details.
- Membership question: Haiku completed its response. Sonnet reached the maximum output-token limit and its response was truncated.
- Mobile design question: both models provided similar, documentation-based guidance.
### Evaluation Conclusion
Haiku performed well for these three questions, with lower response time and estimated API usage cost. Sonnet provided additional detail in some responses but reached the output limit on the membership question.
This is a small qualitative comparison based on three questions and one run per model. It is not a statistically conclusive benchmark. Further testing with more questions is needed.
### Limitations
- Response times can vary with network and API conditions.
- API costs are estimates based on recorded token usage and standard model rates.
- The comparison does not establish overall model accuracy across all Brilliant Directories topics.
- The comparison script can be rerun using `python model_comparison.py`.
