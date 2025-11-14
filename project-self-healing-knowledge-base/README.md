# Self-Healing Knowledge Base

RAG assistant that tracks unanswered/low-confidence queries, triggers Tavily crawls, and re-ingests fresh docs automatically.

## Key Capabilities
- Monitor confidence scores + user feedback
- Schedule ingestion jobs for weak topics
- Tavily -> scraper -> chunk -> Pinecone/Chroma
- LangGraph orchestrator for detection -> crawl -> retrain

## Architecture Highlights
- Conversation agent with telemetry logging
- Background scheduler (APScheduler) for ingestion
- Vector store per knowledge domain

## Core Tech Stack
- LangChain
- LangGraph
- Pinecone
- APScheduler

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
