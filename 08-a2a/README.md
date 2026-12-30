# 08. Agent2Agent (A2A)

An open protocol that lets **agents talk to other agents**, even if built with different frameworks.

- **Agent card**: describes what an agent can do.
- **Task**: a unit of work sent to an agent.
- **Message / Artifact**: the conversation and the output.

**MCP vs A2A:** MCP connects an agent to **tools**. A2A connects an agent to **other agents**.

```mermaid
sequenceDiagram
  participant C as Client agent
  participant R as Remote agent
  C->>R: Get agent card
  R-->>C: Skills
  C->>R: Send task
  R-->>C: Result
```

The example is a **simplified simulation** of the idea, not the real A2A wire format or SDK.

Run: `python example.py`
