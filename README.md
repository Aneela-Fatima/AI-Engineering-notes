# AI Engineering Notes

**Author:** Aneela ([@Aneela-Fatima](https://github.com/Aneela-Fatima))

Short notes, diagrams and example code for each AI engineering topic.

| # | Topic | Needs a package? |
|---|---|---|
| 1 | [Prompt Engineering](01-prompt-engineering) | No |
| 2 | [LLM Fundamentals](02-llm-fundamentals) | No |
| 3 | [RAG and Vector Databases](03-rag) | No |
| 4 | [LangChain](04-langchain) | Yes |
| 5 | [LangGraph](05-langgraph) | Yes |
| 6 | [MCP](06-mcp) | Yes |
| 7 | [AI Agents](07-agents) | No |
| 8 | [A2A](08-a2a) | No |

## How the topics connect

```mermaid
flowchart TD
  L[LLM] --> P[Prompting] --> R[RAG: add knowledge] --> C[LangChain: connect steps]
  C --> G[LangGraph: loops and decisions] --> A[Agents]
  A --> M[MCP: use tools]
  A --> B[A2A: work with agents]
```

## Setup
Requires Python 3.10 or newer.

```bash
python -m venv .venv
source .venv/bin/activate    # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python 03-rag/example.py
```

No API key is needed.
