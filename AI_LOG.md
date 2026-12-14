# AI Tech Consultant – AI Development Log
## AI-Assisted Development
AI assistance was used during development to:
- Understand the assignment requirements and divide the work into three tasks.
- Learn and implement Python, FastAPI, embeddings, vector databases, and multi-agent workflows.
- Debug errors and improve application code.
- Develop and review automated tests.
- Prepare project documentation.
## Development Decisions
- Python was used for all three tasks to maintain a consistent implementation.
- FastAPI exposes the Knowledge Brain functionality.
- Sentence Transformers and ChromaDB support semantic search.
- Anthropic Claude generates model-based answers and reply drafts.
- Human review and approval gates were included in the workflows.
- JSON files store expert answers, feedback, and approval history.
## Testing and Debugging
- Pytest was used to test the three applications.
- The latest full test run passed 60 tests: 20 per task, with zero failures.
- Additional standalone checks covered duplicate expert tasks, duplicate expert answers, and proposal approval.
- The assignment target of at least 20 tests per task has been achieved.
## Limitations and Future Improvements
- Email sending is simulated; no live email account is connected.
- Expert answers are stored separately from ChromaDB and use basic word-overlap matching.
- Model comparison and detailed cost and latency measurements remain future work.
- Additional edge-case testing and production-readiness improvements are recommended.

## Model Evaluation
- Compared Claude Sonnet 5.5 and Claude Haiku 5.5 using three identical knowledge-based questions.
- All six API calls completed successfully.
- Recorded response time, token usage, and estimated API usage cost.
- Haiku was faster and had lower estimated API usage cost in this small test.
- Sonnet reached its 1,000-token output limit on the membership question; this limitation was recorded in EVALS.md.
- Results were saved in `model_comparison_results.json`.
- Reproduction command: `python model_comparison.py`.
