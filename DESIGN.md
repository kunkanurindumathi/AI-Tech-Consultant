\# AI Tech Consultant – System Design



\## 1. Architecture Overview



AI Tech Consultant consists of three connected Python applications.



\- \*\*Task 1 – Knowledge Brain:\*\* Collects Brilliant Directories documentation, processes articles, creates embeddings, stores searchable knowledge, and answers questions through a FastAPI service.

\- \*\*Task 2 – Inbox Agent:\*\* Classifies customer emails, retrieves relevant knowledge, generates reply drafts, and supports human approval.

\- \*\*Task 3 – Meeting to Scope of Work:\*\* Extracts requirements from meeting transcripts, checks product capabilities, tracks changes, estimates effort, and generates proposals.



Task 1 acts as the shared knowledge service for Tasks 2 and 3.



\## 2. Task 1 – Knowledge Brain



\### Data Collection

The scraper collects documentation from the Brilliant Directories Solution Center sitemap. It supports processing articles and maintaining local data.



\### Processing and Storage

Article content is cleaned and divided into chunks. Sentence Transformers generates embeddings, which are stored in ChromaDB for semantic retrieval.



\### Question Answering

FastAPI exposes endpoints for customer questions and image-based questions. The search component retrieves relevant documentation, and the Anthropic Claude API generates answers using the retrieved context.



\### Knowledge Freshness

The pipeline can be run manually and is configured through Windows Task Scheduler for daily execution in the development environment.



\## 3. Task 2 – Inbox Agent



The Inbox Agent follows this workflow:



1\. Reads sample customer emails.

2\. Classifies each email into a category.

3\. Calls the Task 1 API to retrieve relevant information.

4\. Generates a suggested response.

5\. Allows human review, approval, editing, or skipping.

6\. Simulates sending approved emails.

7\. Stores approval and feedback information for future quality checks.



Automatic sending is controlled by an approval tracker and quality checks.



\## 4. Task 3 – Meeting to Scope of Work



The Meeting to Scope of Work workflow:



1\. Reads meeting transcripts.

2\. Extracts customer requirements.

3\. Generates clarification questions where information is missing.

4\. Checks product capabilities through the Task 1 API.

5\. Tracks added, removed, unchanged, and updated requirements across meetings.

6\. Estimates development effort.

7\. Generates a scope of work and client proposal.



\## 5. Technology Choices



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



\## 6. Reliability and Human Oversight



\- API communication connects the applications.

\- Automated tests check important application behavior.

\- Human review is supported before simulated email sending.

\- The system uses retrieved documentation to ground answers.

\- API keys are stored in environment variables rather than source code.



\## 7. Limitations



\- Task 2 uses sample emails and simulated sending, not a live email account.

\- The quality of answers depends on documentation coverage and retrieval quality.

\- The system requires an Anthropic API key for model-generated responses.

\- Daily scheduling is configured in the development environment and must be configured separately on another machine.

