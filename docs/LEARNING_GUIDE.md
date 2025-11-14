# Learning & Review Guide

Use this guide as a self-paced curriculum to revisit everything you built in the LangChain course. The recommended loop for each module is:

1. **Warm-up** – skimming the listed files to remember the architecture.
2. **Hands-on run** – execute the project end-to-end with your own prompts/data.
3. **Explain-back** – write or record a short summary of what the agent is doing and why.
4. **Extend** – implement one of the stretch ideas before moving on.

> Tip: Keep a study journal. After every module capture (a) what surprised you, (b) what you would change in production, and (c) ideas for demos.

---

## Module 01 – Prompted Summaries (`projects/01-hello-world`)
- **Key files:** `main.py`, `pyproject.toml`
- **Concepts:** prompt templating, chaining (`PromptTemplate | LLM`), swapping providers (OpenAI vs. Ollama), environment loading.
- **What to do:**
  1. Trace how `information` flows through the template and into `chain.invoke`.
  2. Swap `ChatOpenAI` for `ChatOllama` (gemma or llama model) and record latency/quality differences.
  3. Edit the prompt to produce a JSON summary with specific keys; validate the output format manually.
- **Reflection prompts:** When should you use templates vs. plain strings? How would you parameterize tone or length for UI controls?
- **Stretch:** Add a CLI argument for the biography text source and persist summaries to disk.

## Module 02 – Search Agent (`projects/02-search-agent`)
- **Key files:** `main.py`, `pyproject.toml`
- **Concepts:** tool registration (`TavilySearch`), `create_agent`, structured responses with Pydantic.
- **What to do:**
  1. Inspect `AgentResponse` to see how LangChain enforces schema validation.
  2. Modify the Tavily query to accept user input; test failure paths (no results, API errors).
  3. Print the timestamps for every tool call to understand latency.
- **Reflection prompts:** How do typed outputs reduce hallucinations? What other tools would complement Tavily?
- **Stretch:** Add a `WebBrowser` or `Serper` tool and route between them based on the query topic.

## Module 03 – ReAct Search Agent (`projects/03-react-search-agent`)
- **Key files:** `main.py`, `schemas.py`, `prompt.py`
- **Concepts:** ReAct prompting loop, tool call traces, LangChain `response_format`.
- **What to do:**
  1. Walk through a single invocation and note every Thought/Action/Observation cycle.
  2. Enforce citation formatting in `AgentResponse` (e.g., add `title` fields or descriptions).
  3. Enable verbose logging and capture a trace in LangSmith/Langfuse (optional).
- **Reflection prompts:** When would you prefer this agent over the simpler Module 02 agent? What monitoring hooks would you add?
- **Stretch:** Add a "reflection" step that critiques the draft answer using Tavily again before finalizing.

## Module 04 – ReAct Algorithm by Hand (`projects/04-react-algo`)
- **Key files:** `main.py`, `callbacks.py`
- **Concepts:** manual tool-call orchestration via `bind_tools`, handling `tool_calls`, custom callback logging.
- **What to do:**
  1. Read `AgentCallbackHandler` to see how to intercept prompts/responses.
  2. Add another tool (e.g., word frequency counter) and verify tool routing still works.
  3. Simulate a tool failure and decide how you'd retry or fail gracefully.
- **Reflection prompts:** What visibility does the callback give you that normal logging does not?
- **Stretch:** Convert this script into a LangGraph with explicit Tool, LLM, and Decision nodes.

## Module 05 – RAG Gist Assistant (`projects/05-rag-gist`)
- **Key files:** `ingestion.py`, `main.py`, `mediumblog1.txt`
- **Concepts:** document loading/splitting, Pinecone vector stores, LC hub retrieval prompts.
- **What to do:**
  1. Run `ingestion.py` end-to-end against a temporary Pinecone index.
  2. Replace the provided text file with one of your articles; monitor chunk counts.
  3. Enable conversational memory by caching previous answers locally.
- **Reflection prompts:** How would you secure ingestion jobs in production? What metrics prove the retriever works?
- **Stretch:** Swap Pinecone for Chroma or LanceDB and compare latency/recall.

## Module 06 – Chat With Your PDF (`projects/06-chat-with-your-pdf`)
- **Key files:** `main.py`, `react.pdf`
- **Concepts:** PDF loading, FAISS vector stores, retrieval chains, LangChain hub prompts.
- **What to do:**
  1. Step through the script and map where vectors are saved/loaded on disk.
  2. Build a simple Streamlit/Gradio frontend that wraps the retrieval chain.
  3. Experiment with different chunk sizes and observe the impact on answer quality.
- **Reflection prompts:** What additional metadata would you store in the vector index? How do you keep FAISS stores versioned?
- **Stretch:** Integrate Tavily to fact-check PDF answers before returning them.

## Module 07 – Code Interpreter & Router (`projects/07-code-interpreter`)
- **Key files:** `main.py`, `episode_info.csv`
- **Concepts:** Python REPL tool, CSV agent toolkit, router agent with multi-tool orchestration.
- **What to do:**
  1. Trace how instructions flow into the ReAct base prompt and how the router decides which tool to call.
  2. Add logging around `python_agent_executor_wrapper` to capture every snippet executed.
  3. Extend the CSV agent to join multiple files or run SQL over DuckDB instead of pandas.
- **Reflection prompts:** How might you sandbox or meter code execution in a real product?
- **Stretch:** Add a third tool (e.g., Tavily) and implement a scoring heuristic that decides between tools without LLM help.

---

## Capstone Ideas
1. **Docs RAG Assistant** – Combine Modules 05 & 06 into a LangGraph workflow that ingests PDFs and responds with fact-checked answers.
2. **Ice Breaker Agent** – Extend Module 02 with social profile scraping, conversation starters, and memory (per your resume bullet).
3. **Reliability Harness** – Write pytest suites that assert schema compliance, tool routing, and retrieval freshness for every module.

Work through the modules sequentially or pick the ones most relevant to the resume stories you want to tell. Once you can re-implement the highlights without looking, you'll have a fresh mental model of the entire course.
