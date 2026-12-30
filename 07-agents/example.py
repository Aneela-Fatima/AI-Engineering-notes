"""The agent loop by hand. decide() stands in for an LLM."""


def add(a: float, b: float) -> float:
    return a + b


TOOLS = {"add": add}


def decide(goal: dict, history: list) -> dict:
    if not history:
        return {"tool": "add", "args": goal}
    return {"answer": f"The total is {history[-1]}"}


def run(goal: dict, max_steps: int = 5) -> str:
    history = []
    for _ in range(max_steps):  # guardrail against endless loops
        action = decide(goal, history)
        if "answer" in action:
            return action["answer"]
        history.append(TOOLS[action["tool"]](**action["args"]))
    return "Step limit reached"


if __name__ == "__main__":
    print(run({"a": 2, "b": 3}))
