# 06. Model Context Protocol (MCP)

An open standard for connecting AI apps to tools and data. Write a server once and any MCP-compatible app can use it.

- **Host**: the AI app.
- **Client**: the connector inside the host.
- **Server**: offers **tools** (actions), **resources** (data) and **prompts** (templates).

```mermaid
flowchart LR
  subgraph Host[AI application]
    M[LLM] --- C[MCP client]
  end
  C <-->|JSON-RPC| S[MCP server] --> D[(Files / DB / API)]
```

`server.py` exposes one tool. Running it waits for a client to connect, so it prints nothing.

Run: `python server.py` (or point an MCP client at it)
