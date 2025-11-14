# AI Due Diligence Desk

Automates startup research by ingesting decks/docs, pulling market intel via Tavily, and generating structured diligence memos stored in Pinecone for QA.

## Key Capabilities
- Batch ingestion of decks, memos, KPIs
- Market intel enrichment via Tavily + Crunchbase API
- Structured Pydantic outputs (team, market, risks, follow-ups)
- LangGraph workflow for repeated updates

## Architecture Highlights
- Doc ingestion -> Pinecone namespace
- Graph nodes for ingest, enrich, summarize, QA
- Optional Streamlit view for analysts

## Core Tech Stack
- LangChain
- LangGraph
- Pinecone
- Tavily

## Getting Started
1. Create a virtual environment inside this folder and activate it.
2. Install dependencies: `pip install -e .` or `pip install -r requirements` (via `pyproject` generated dependencies).
3. Add the required environment variables (see below) to a local `.env` file.
4. Implement the LangGraph nodes, tools, and RAG pipelines inside `src/main.py` and supporting modules.

### Required Environment Variables
- `OPENAI_API_KEY`
- `PINECONE_API_KEY`
- `PINECONE_ENVIRONMENT`
- `TAVILY_API_KEY`

## Suggested Next Steps
- Flesh out the LangGraph graph nodes, tool definitions, and storage integrations described above.
- Add tests/notebooks that exercise the happy paths and guardrails.
- Wire the project into your overarching Agentic_AI portfolio README.
