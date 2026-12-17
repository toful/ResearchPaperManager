# Research Paper Manager

[![License](https://img.shields.io/github/license/toful/ResearchPaperManager?style=plastic)](https://github.com/toful/ResearchPaperManager)

Research-oriented application for organizing scientific literature, maintaining structured paper notes, and producing evidence-grounded literature reviews.

The project combines:

- A personal database of scientific papers and bibliographic metadata
- Manual paper registration and local PDF storage
- Keyword-based search and, in later phases, semantic retrieval
- Brief summaries and extended summaries with rich content
- BibTeX references for reuse and export
- Local AI-assisted literature review generation using Ollama (TBD)

The goal is to support literature organization, paper comparison, bibliographic reuse, and the preparation of scientific state-of-the-art reviews without relying on cloud AI services.

> **Development status:** Work in progress. The features described below are the target architecture; not all are implemented yet. Initial development focuses on manual paper management and PDF attachments. AI-assisted reviews are planned for later phases.

## Conceptual Model

### 1. Scientific Paper Library

Each paper record can contain:

- Title, ordered authors, publication year, journal or conference
- DOI, URL, original abstract
- Keywords and personal notes
- A brief summary
- An extended summary in English, including headings, equations, tables and images
- A BibTeX reference
- One or more locally stored PDF attachments

**Paper entry is manual.** Automatic metadata extraction from PDFs, DOI lookups and automatic BibTeX import are intentionally outside the initial scope. A PDF can be attached to a manually created record.

### 2. Search and Retrieval

The first implementation supports filtering by title, author, year and keyword. Planned extensions include SQLite FTS5 full-text search and semantic search over indexed content with ChromaDB and a local embedding model.

### 3. Literature Review Generation (planned)

The researcher specifies a topic, reviews the relevant papers suggested by the system, and selects which papers may be used. A local language model then helps build a structured state-of-the-art review, including comparisons, limitations and potential research gaps.

Generated claims should be traceable to selected papers and, where available, to source passages or PDF pages. Model-generated content requires researcher verification; citations and research gaps must not be treated as independently validated.

Planned export formats include Markdown, LaTeX and Word, together with BibTeX references.

## Technology Stack

| Layer | Technology | Purpose |
| --- | --- | --- |
| Backend | Python 3.11+, FastAPI | REST API and application logic |
| Database | SQLite, SQLAlchemy 2.x, Alembic | Structured data and migrations |
| Frontend | React, TypeScript, Vite | Local browser interface |
| Rich-text editor | TipTap | Extended English summaries |
| PDF storage | Local filesystem | Original paper files |
| Search (planned) | SQLite FTS5, ChromaDB | Text and semantic retrieval |
| AI (planned) | Ollama | Local inference |
| Tests | pytest, Vitest | Backend and frontend validation |


## Repository Structure

The intended layout is:

```text
research-paper-manager/
├── README.md
├── .gitignore
├── backend/
│   ├── app/
│   │   ├── api/
│   │   ├── models/
│   │   ├── schemas/
│   │   ├── services/
│   │   ├── database/
│   │   └── main.py
│   ├── tests/
│   ├── alembic/
│   ├── alembic.ini
│   └── requirements.txt
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   ├── pages/
│   │   ├── services/
│   │   └── types/
│   └── package.json
├── data/
│   ├── papers/
│   ├── images/
│   └── database/
├── docs/
└── prompts/
```

Some directories and files will be created during implementation. `data/` contains private local content.

## Installation

### Prerequisites

- Python 3.11 or newer
- Node.js and npm compatible with the installed Vite version
- Git
- Ollama and Aider **only** for AI features

Commands below assume Linux and are run from the repository root unless stated otherwise.

### 1. Clone or enter the project

```bash
git clone github.com/toful/ResearchPaperManager
cd ResearchPaperManager
```


### 2. Set up the backend

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r backend/requirements.txt
```

When Alembic configuration and migrations have been implemented, initialize or upgrade the database with:

```bash
alembic -c backend/alembic.ini upgrade head
```

The database URL and data paths must match the application's configuration. Consult `backend/.env.example` if that file is added by the implementation.

### 3. Set up the frontend

```bash
cd frontend
npm install
cd ..
```

## Running the Application

Open two terminals from the repository root.

**Terminal 1: Backend**

```bash
source .venv/bin/activate
uvicorn backend.app.main:app --reload --host 127.0.0.1 --port 8000
```

API documentation (once the backend is implemented):

- http://127.0.0.1:8000/docs
- http://127.0.0.1:8000/api/health

**Terminal 2: Frontend**

```bash
cd frontend
npm run dev
```

Open the local address printed by Vite, usually http://localhost:5173.

> These commands describe the intended development setup. Until the corresponding backend, migrations and frontend tasks are completed, some commands or endpoints may not yet work. If the frontend and backend run on different local ports, CORS must allow the frontend origin.

## Main Workflows

### Add a Paper

1. Open **Add Paper**.
2. Enter bibliographic details, authors and keywords manually.
3. Write the brief summary and extended summary.
4. Add the BibTeX entry and optional personal notes.
5. Attach the original PDF.
6. Save the paper to the local library.

### Search the Library

Use keyword, title, author or year filters to locate records. Semantic search will be added in a later phase.

### Generate a Literature Review (planned)

1. Specify a research topic.
2. Inspect the retrieved candidate papers.
3. Select the papers to include.
4. Provide scope and structure instructions.
5. Generate a draft using a local model.
6. Verify evidence, citations and interpretations before export.

## Data Storage and Privacy

- Bibliographic records and summaries are stored in SQLite.
- PDF files and embedded images are stored in local directories.
- File paths are stored in the database rather than PDF binary contents.
- AI inference is intended to run locally through Ollama.
- No cloud services are required for the core workflow.
- Local storage does not automatically provide encryption, access control or backups. Protect and back up `data/` appropriately.

## Development and Testing

Backend tests (once implemented):

```bash
source .venv/bin/activate
python -m pytest backend/tests
```

Frontend tests (once configured):

```bash
cd frontend
npm run test
```

The frontend test command depends on the test script created during implementation.

Development is organized into incremental tasks:

1. FastAPI application and health endpoint
2. SQLAlchemy models and Alembic migrations
3. Paper management REST API
4. Local PDF attachment handling
5. React library interface
6. Manual paper entry and rich-text editor
7. Full-text search and BibTeX export
8. Ollama integration and assisted summaries
9. Semantic retrieval
10. Evidence-grounded literature review generation and export

Each task should include tests and be validated before proceeding.

## Scope and Limitations

- This is a personal research tool, not a bibliographic authority or a substitute for checking original papers.
- Metadata and summaries are entered and reviewed by the researcher.
- PDF parsing, automatic metadata extraction and DOI lookup are not part of the initial import workflow.
- The quality of AI-assisted synthesis depends on the selected model, retrieved evidence and human review.
- Large collections may require indexing and incremental processing rather than loading all papers into a model context at once.

## Author

* **Cristòfol Daudén Esmel** - [toful](https://github.com/toful)

## Backend Execution Instructions

1. Create a virtual environment:
    ```bash
    python3 -m venv .venv
    source .venv/bin/activate
    ```

2. Install dependencies:
    ```bash
    python -m pip install -r backend/requirements.txt
    ```

3. Run the backend:
    ```bash
    uvicorn backend.app.main:app --reload --host 127.0.0.1 --port 8000
    ```

4. Access the API documentation:
    - http://127.0.0.1:8000/docs
    - http://127.0.0.1:8000/api/health
