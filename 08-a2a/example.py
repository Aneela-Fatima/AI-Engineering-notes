"""Simplified simulation of two agents cooperating (not the real A2A SDK)."""


class SummaryAgent:
    card = {"name": "summariser", "skills": ["summarise"]}

    def handle(self, task: dict) -> dict:
        first = task["text"].split(".")[0] + "."
        return {"status": "completed", "result": first}


def client(remote, text: str) -> str:
    if "summarise" not in remote.card["skills"]:
        raise ValueError("Agent cannot do this task")
    return remote.handle({"skill": "summarise", "text": text})["result"]


if __name__ == "__main__":
    print(client(SummaryAgent(), "A2A lets agents cooperate. It is an open protocol."))
