# 03. RAG and Vector Databases

**RAG (Retrieval-Augmented Generation)**: find relevant text first, then give it to the model with the question. This reduces hallucination and lets the model use your own data.

1. **Load** documents
2. **Chunk** them into small pieces
3. **Embed** each chunk
4. **Store** in a vector database (Chroma, FAISS)
5. **Retrieve** the closest chunks to the question
6. **Generate** an answer from them

```mermaid
flowchart LR
  subgraph Indexing
    D[Documents] --> C[Chunks] --> E[Embeddings] --> V[(Vector DB)]
  end
  Q[Question] --> QE[Embed question] --> V
  V --> R[Top chunks] --> P[Prompt] --> L[LLM] --> A[Answer]
  Q --> P
```

The example uses **word counts** as a simple stand-in for embeddings. Real systems use an embedding model, which also matches by meaning.

Run: `python example.py`
