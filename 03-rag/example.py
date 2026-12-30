"""RAG retrieval from scratch, standard library only."""
import math
import re
from collections import Counter

DOCS = [
    "RAG retrieves relevant documents before the model answers.",
    "LangGraph builds agent workflows as graphs with state.",
    "MCP connects AI applications to tools and data sources.",
]


def embed(text: str) -> Counter:
    return Counter(re.findall(r"[a-z]+", text.lower()))


def cosine(a: Counter, b: Counter) -> float:
    dot = sum(a[w] * b[w] for w in a)
    norm = math.sqrt(sum(v * v for v in a.values()) * sum(v * v for v in b.values()))
    return dot / norm if norm else 0.0


def retrieve(question: str, k: int = 1) -> list:
    q = embed(question)
    return sorted(DOCS, key=lambda d: cosine(q, embed(d)), reverse=True)[:k]


if __name__ == "__main__":
    question = "How does MCP connect to tools?"
    context = "\n".join(retrieve(question))
    print(f"Answer using only this context:\n{context}\n\nQuestion: {question}")
