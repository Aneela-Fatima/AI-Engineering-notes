"""A LangGraph loop that retries until a condition is met."""
from typing import TypedDict

from langgraph.graph import END, START, StateGraph


class State(TypedDict):
    attempts: int


def write(state: State) -> State:
    attempts = state["attempts"] + 1
    print(f"Draft {attempts}")
    return {"attempts": attempts}


def check(state: State) -> str:
    return END if state["attempts"] >= 3 else "write"


graph = StateGraph(State)
graph.add_node("write", write)
graph.add_edge(START, "write")
graph.add_conditional_edges("write", check)
app = graph.compile()

if __name__ == "__main__":
    print(app.invoke({"attempts": 0}))
