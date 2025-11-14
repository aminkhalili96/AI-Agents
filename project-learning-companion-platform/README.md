# Learning Companion Platform

Upload course PDFs, build Pinecone indexes, run conversational tutoring with memory and self-assessment checkpoints.

## Key Capabilities
- Multi-document ingestion with progress tracking
- LangGraph tutor that alternates between teaching + quizzes
- Memory store capturing learner goals
- Optional Tavily fact-check to avoid hallucinations

## Architecture Highlights
- Ingestion workers + Pinecone
- Tutor graph: Teach -> Quiz -> Reflect
- Front-end via Streamlit/Next.js (API provided)

## Core Tech Stack
- LangChain
- LangGraph
- Pinecone
- Streamlit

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
