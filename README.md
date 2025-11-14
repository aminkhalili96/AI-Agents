# AI Agents Practice Lab

This repository mirrors the seven hands-on LangChain/LangGraph projects from [`emarco177/langchain-course`](https://github.com/emarco177/langchain-course) so you can revisit every concept locally. Each project lives in `projects/<module>` with its own isolated `pyproject.toml`, `uv.lock`, entrypoint, and supporting data files.

## Repo Layout
| Path | What you practice | Key integrations |
| --- | --- | --- |
| `projects/01-hello-world` | Prompt templates chained to an LLM for controlled summaries | LangChain Core, `ChatOpenAI` |
| `projects/02-search-agent` | Tool-calling agent with structured outputs | `TavilySearch`, Pydantic schemas |
| `projects/03-react-search-agent` | ReAct loop with fact-checked search answers | LangChain Agents, Tavily |
| `projects/04-react-algo` | Manual tool-call orchestration and callbacks | `bind_tools`, LangChain callbacks |
| `projects/05-rag-gist` | Production-style RAG with ingestion + Pinecone retrieval | Pinecone, LangChain hub retrieval prompt |
| `projects/06-chat-with-your-pdf` | Chunk + embed PDF content and chat over FAISS | `PyPDFLoader`, FAISS, OpenAI embeddings |
| `projects/07-code-interpreter` | Router agent that dispatches to a Python REPL or CSV agent | `PythonREPLTool`, CSV toolkit, multi-tool routing |

## Getting Started
1. **Install dependencies manager** – the projects ship with `pyproject.toml` + `uv.lock`. Install [`uv`](https://github.com/astral-sh/uv) or use `pip`/`poetry` if you prefer.
2. **Create environment variables** – copy the `.env` template below into each project root (or set globally):
   ```bash
   OPENAI_API_KEY=sk-...
   TAVILY_API_KEY=tvly-...      # 02 & 03
   PINECONE_API_KEY=pcn-...     # 05
   INDEX_NAME=your-pinecone-index
   ```
   The PDF/RAG projects also need access to the bundled documents (no downloads required).
3. **Run a project**
   ```bash
   cd projects/02-search-agent
   uv sync            # or: pip install -e .
   uv run python main.py
   ```
   Swap the directory to explore a different module.

## Learning Guide
A structured learning plan—complete with checkpoints, exercises, and reflection prompts—is available in [`docs/LEARNING_GUIDE.md`](docs/LEARNING_GUIDE.md). Work through it sequentially to refresh every topic you originally covered in the course.

## Attribution
Source material and starter code are adapted from [emarco177/langchain-course](https://github.com/emarco177/langchain-course). This forked layout exists solely for personal study and portfolio purposes.
