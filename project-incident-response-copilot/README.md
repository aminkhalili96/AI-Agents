# Incident Response Copilot

Agent monitors logs/API feeds, summarizes anomalies, runs Python calculations, and suggests mitigations with auto-ticket drafts.

## Key Capabilities
- Webhook/stream ingestion of alert payloads
- Notebook-style Python tool for quick math
- Search + RAG over runbooks
- Auto-generate Jira/ServiceNow ticket drafts

## Architecture Highlights
- Async consumer -> LangGraph reasoning loop
- Toolset: Tavily, Python REPL, Runbook retriever
- Notification adapters (Slack/Email)

## Core Tech Stack
- LangChain
- LangGraph
- Tavily
- Python REPL Tool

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
