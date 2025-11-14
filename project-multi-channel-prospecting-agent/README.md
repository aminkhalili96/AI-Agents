# Multi-Channel Prospecting Agent

Extends the Ice Breaker agent to ingest LinkedIn/Twitter/website intel, enrich with Tavily, and craft outreach cadences across email + social.

## Key Capabilities
- Scrape + normalize prospect profiles from LinkedIn, Twitter, Crunchbase, custom RSS
- Use LangGraph router to pick the best outreach style per channel
- Schedule follow-ups and calendar blocks via API hooks
- Render compliance logs showing data sources + opt-out status

## Architecture Highlights
- Ingestion worker (Scrapin/Twitter API/Tavily) -> Profile store
- LangGraph planner decides channel order and tone
- Email + DM templates stored in PromptHub for fast iteration

## Core Tech Stack
- LangChain
- LangGraph
- Tavily
- LinkedIn/Twitter/Scrapin APIs
- SendGrid or Gmail API

## Getting Started
1. Create a virtual environment inside this folder and activate it.
2. Install dependencies: `pip install -e .` or `pip install -r requirements` (via `pyproject` generated dependencies).
3. Add the required environment variables (see below) to a local `.env` file.
4. Implement the LangGraph nodes, tools, and RAG pipelines inside `src/main.py` and supporting modules.

### Required Environment Variables
- `OPENAI_API_KEY`
- `TAVILY_API_KEY`
- `SCRAPIN_API_KEY`
- `TWITTER_BEARER`
- `SENDGRID_API_KEY`

## Suggested Next Steps
- Flesh out the LangGraph graph nodes, tool definitions, and storage integrations described above.
- Add tests/notebooks that exercise the happy paths and guardrails.
- Wire the project into your overarching Agentic_AI portfolio README.
