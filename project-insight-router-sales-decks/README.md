# Insight Router for Sales Decks

Router agent that can answer questions about PDF decks (FAISS) and accompanying CSV metrics via Python/CSV tools.

## Key Capabilities
- PDF ingestion -> FAISS vector store
- CSV/Excel ingestion -> pandas agent
- Router decides whether to query documents, run pandas, or execute Python
- Streamlined CLI + API for reps prepping for calls

## Architecture Highlights
- Ingestion CLI (pypdf + langchain text splitter)
- LangGraph router with PDF retriever + CSV tool
- FastAPI endpoint for UI integration

## Core Tech Stack
- LangChain
- FAISS
- pandas
- FastAPI

## Getting Started
1. Create a virtual environment inside this folder and activate it.
2. Install dependencies: `pip install -e .` or `pip install -r requirements` (via `pyproject` generated dependencies).
3. Add the required environment variables (see below) to a local `.env` file.
4. Implement the LangGraph nodes, tools, and RAG pipelines inside `src/main.py` and supporting modules.

### Required Environment Variables
- `OPENAI_API_KEY`

## Suggested Next Steps
- Flesh out the LangGraph graph nodes, tool definitions, and storage integrations described above.
- Add tests/notebooks that exercise the happy paths and guardrails.
- Wire the project into your overarching Agentic_AI portfolio README.
