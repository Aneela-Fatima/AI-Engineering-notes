# 07. AI Agents

An **agent** is a model that can choose actions: it picks a tool, reads the result, and continues until the task is done.

**Parts:** model (decides), tools (act), memory (history), loop (repeat), guardrails (limits).

```mermaid
flowchart LR
  G[Goal] --> T[Think] --> A[Call tool] --> O[Observe result]
  O --> T
  T -->|done| F[Final answer]
```

Agent SDKs run this loop for you. The example writes the loop by hand so each step is visible. The "model" is a simple rule, not a real LLM.

Run: `python example.py`
