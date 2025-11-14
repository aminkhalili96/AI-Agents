# AI Compliance Guardrail

Agent that reviews LLM outputs with LangGraph reflexive steps, external search validation, and final allow/deny decisions with explanations.

## Key Capabilities
- Initial draft review with policy tags
- Tavily verification for cited facts
- Self-critique + revise loop
- Audit log + FastAPI endpoint for gating other services

## Architecture Highlights
- LangGraph nodes: Draft -> PolicyCheck -> FactCheck -> Finalizer
- Pydantic schemas for approval decisions
- Event bus/webhook for logging to ELK/Snowflake

## Core Tech Stack
- LangChain
- LangGraph
- Tavily
- FastAPI

## Getting Started
1. Create a virtual environment inside this folder and activate it.
2. Install dependencies: `pip install -e .` or `pip install -r requirements` (via `pyproject` generated dependencies).
3. Add the required environment variables (see below) to a local `.env` file.
4. Implement the LangGraph nodes, tools, and RAG pipelines inside `src/main.py` and supporting modules.

### Required Environment Variables
- `OPENAI_API_KEY`
- `TAVILY_API_KEY`

## Suggested Next Steps
- Flesh out the LangGraph graph nodes, tool definitions, and storage integrations described above.
- Add tests/notebooks that exercise the happy paths and guardrails.
- Wire the project into your overarching Agentic_AI portfolio README.
