# 02. LLM Fundamentals

A **Large Language Model** predicts the next token, one at a time.

- **Token**: a word or piece of a word.
- **Embedding**: a list of numbers that represents meaning.
- **Attention**: lets each token look at other relevant tokens.
- **Context window**: how much text the model can see at once.
- **Temperature**: low = predictable, high = more random.
- **Hallucination**: a confident but wrong answer.

```mermaid
flowchart LR
  A[Text] --> B[Tokens] --> C[Embeddings] --> D[Transformer layers]
  D --> E[Probabilities] --> F[Next token]
  F -->|repeat| B
```

The example shows how temperature changes next-token probabilities.

Run: `python example.py`
