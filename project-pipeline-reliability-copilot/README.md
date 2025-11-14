# Pipeline Reliability Copilot

LangGraph-driven watchdog that monitors an existing RAG/chatbot pipeline, reruns Tavily fact checks, critiques answers with Reflexion loops, and emits typed remediation tasks.

## Key Capabilities
- Continuously replay recent conversations and re-score answers for hallucinations
- Trigger Tavily fact checks + custom tools before approving outputs
- Produce structured incident reports (Pydantic) and corrective prompts
- Expose a Typer CLI so ops engineers can run spot-audits

## Architecture Highlights
- LangGraph flow: Intake -> Judge -> Fact-Checker -> Reflexion -> Corrective Action
- Event bus / webhook listener pushes pipeline transcripts into the graph
- Storage of findings in JSONL/Vector store for historical analytics

## Core Tech Stack
- LangChain 1.x
- LangGraph
- OpenAI / GPT-4o
- Tavily Search
- Python Typer CLI
- Rich logging

## Getting Started
1. Create a virtual environment inside this folder and activate it.
2. Install dependencies: `pip install -e .` or `pip install -r requirements` (via `pyproject` generated dependencies).
3. Add the required environment variables (see below) to a local `.env` file.
4. Implement the LangGraph nodes, tools, and RAG pipelines inside `src/main.py` and supporting modules.

### Required Environment Variables
- `OPENAI_API_KEY`
- `TAVILY_API_KEY`
- `LANGCHAIN_API_KEY`
- `LANGCHAIN_PROJECT`

## Suggested Next Steps
- Flesh out the LangGraph graph nodes, tool definitions, and storage integrations described above.
- Add tests/notebooks that exercise the happy paths and guardrails.
- Wire the project into your overarching Agentic_AI portfolio README.
