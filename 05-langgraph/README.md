# 05. LangGraph

Builds workflows as a **graph**, which allows loops and decisions.

- **State**: shared data.
- **Node**: a function that updates the state.
- **Edge**: the path to the next node.
- **Conditional edge**: chooses the path based on state.

A chain goes one way. A graph can go back and retry.

```mermaid
flowchart TD
  S((Start)) --> W[write]
  W --> C{3 attempts done?}
  C -->|no| W
  C -->|yes| E((End))
```

Run: `python example.py`
