# Research Ops Workbench

Docs RAG Assistant + Pinecone + Streamlit dashboard for uploading PDFs/URLs, running ingestion, and chatting with citations + memory.

## Key Capabilities
- Drag-and-drop ingestion for PDFs/URLs (Tavily crawler)
- Worker pipeline that chunks, embeds, and upserts to Pinecone
- Streamlit chat UI with conversation memory + citation highlighting
- Relevance scoring dashboard and ingestion job history

## Architecture Highlights
- FastAPI ingestion service + background workers
- Pinecone vector store w/ namespaces per project
- LangGraph conversation agent w/ doc + memory retrievers

## Core Tech Stack
- Streamlit
- FastAPI
- Pinecone
- LangChain
- LangGraph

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
