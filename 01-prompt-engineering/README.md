# 01. Prompt Engineering

A **prompt** is the instruction you give a model. Clear input gives useful output.

## Core principles
1. **Be specific**: say the task, audience, length and format.
2. **Use delimiters** (`<text>...</text>`) to separate instructions from data.
3. **Show examples** (few-shot) when format matters.
4. **Ask for steps** on reasoning tasks.
5. **Iterate**: write, test, fix.

| Technique | Use when |
|---|---|
| Zero-shot | Task is simple |
| Few-shot | You need a fixed style or format |
| Step-by-step | Maths or logic |
| Role prompt | Tone or domain matters |

```mermaid
flowchart LR
  A[Write prompt] --> B[Run model] --> C[Check output]
  C -->|not good| A
  C -->|good| D[Use it]
```

Run: `python example.py`
