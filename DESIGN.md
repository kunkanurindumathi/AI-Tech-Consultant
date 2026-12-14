# AI Tech Consultant – System Design
## 1. Architecture Overview
AI Tech Consultant consists of three connected Python applications.
- **Task 1 – Knowledge Brain:** Collects Brilliant Directories documentation, processes articles, creates embeddings, stores searchable knowledge, and answers questions through a FastAPI service.
- **Task 2 – Inbox Agent:** Classifies customer emails, retrieves relevant knowledge, generates reply drafts, and supports human approval.
- **Task 3 – Meeting to Scope of Work:** Extracts requirements from meeting transcripts, checks product capabilities, tracks changes, estimates effort, and generates proposals.
Task 1 acts as the shared knowledge service for Tasks 2 and 3. The applications communicate through HTTP API requests.
## 2. Task 1 – Knowledge Brain
### Data Collection
The scraper collects documentation from the Brilliant Directories Solution Center sitemap. It supports processing articles and maintaining local data.
### Processing and Storage
Article content is cleaned and divided into chunks. Sentence Transformers generates embeddings, which are stored in ChromaDB for semantic retrieval.
### Question Answering
FastAPI exposes endpoints for customer questions and image-based questions. The search component retrieves relevant documentation, and the Anthropic Claude API generates answers using the retrieved context.
The system returns answers with available documentation sources and is designed to avoid presenting unsupported information as confirmed facts.
### Knowledge Freshness
The pipeline can be run manually and is configured through Windows Task Scheduler for daily execution in the development environment.
### Expert Knowledge Workflow
When the documentation search finds no relevant articles, the system can create an expert task. An expert can submit an answer through the API.
Expert questions and answers are stored separately in JSON files. The system can search these saved answers and reuse relevant information in later responses.
Repeated pending questions reuse an existing task, and repeated expert answers are not stored twice.
The expert knowledge store currently uses basic word-overlap matching rather than semantic vector search.
## 3. Task 2 – Inbox Agent
The Inbox Agent follows this workflow:
1. Reads sample customer emails.
2. Classifies each email into a category.
3. Calls the Task 1 API to retrieve relevant information.
4. Generates a suggested response using available knowledge.
5. Allows human review, approval, editing, or skipping.
6. Simulates sending approved emails.
7. Stores approval and feedback information for future quality checks.
Automatic sending is controlled by an approval tracker. It requires 20 unchanged approvals and five successful quality checks for the email category.
An edited response resets the unchanged approval count. A failed quality check also resets the count.
Email delivery is simulated and is not connected to a live email account.
## 4. Task 3 – Meeting to Scope of Work
The Meeting to Scope of Work workflow:
1. Reads meeting transcripts.
2. Extracts customer requirements.
3. Generates clarification questions where information is missing.
4. Checks product capabilities through the Task 1 API.
5. Tracks added, removed, and unchanged requirements across meetings.
6. Estimates development effort.
7. Generates a scope of work and client proposal.
8. Requests human approval before the proposal proceeds to client review.
The approval gate accepts YES as approval. Any other response leaves the proposal unapproved.
The current workflow records the approval result locally. It does not automatically send proposals to clients.
## 5. Technology Choices
| Technology | Purpose |
|---|---|
| Python | Main application language |
| FastAPI | Knowledge Brain API |
| Anthropic Claude | Answer and content generation |
| Sentence Transformers | Text embeddings |
| ChromaDB | Vector storage and retrieval |
| Beautiful Soup | HTML parsing |
| Requests / HTTPX | HTTP communication |
| Pytest | Automated testing |
| JSON | Local task, feedback, and approval storage |
## 6. Reliability and Human Oversight
- API communication connects the applications.
- Automated tests check important application behavior.
- Human review is supported before simulated email sending.
- Human approval is required before a proposal proceeds to client review.
- Retrieved documentation is used to ground generated answers.
- Missing documentation can trigger an expert task.
- Duplicate pending expert tasks are prevented.
- API keys are stored in environment variables rather than source code.
- Image uploads are validated for supported file types, empty content, and file size.
- Errors in API processing are handled without exposing internal exception details to API users.
## 7. Limitations
- Task 2 uses sample emails and simulated sending, not a live email account.
- The current test suite contains 10 automated tests per task; the assignment target of 20 per task has not been reached.
- Expert answers are stored separately from the ChromaDB documentation index.
- Expert answer matching uses basic word overlap.
- The quality of answers depends on documentation coverage and retrieval quality.
- The system requires an Anthropic API key for model-generated responses.
- Model comparisons and detailed cost and latency measurements have not yet been completed.
- Daily scheduling is configured in the development environment and must be configured separately on another machine.
- Proposal approval is recorded locally and does not perform external client delivery.
