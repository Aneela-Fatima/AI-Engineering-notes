# 04. LangChain

A framework that joins prompts, models and parsers into **chains**.

- **Prompt template**: a prompt with variables.
- **Model**: the LLM.
- **Output parser**: turns the reply into usable data.
- **`|` operator (LCEL)**: passes one step's output to the next.

```mermaid
flowchart LR
  I[Input] --> P[Prompt template] --> M[Model] --> O[Output parser] --> R[Result]
```

The example uses a **fake model** so it runs without an API key. Swap it for a real chat model later.

Run: `python example.py`
