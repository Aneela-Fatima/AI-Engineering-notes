"""Softmax with temperature on made-up next-token scores."""
import math


def softmax(scores: dict, temperature: float = 1.0) -> dict:
    top = max(scores.values())
    exp = {t: math.exp((s - top) / temperature) for t, s in scores.items()}
    total = sum(exp.values())
    return {t: v / total for t, v in exp.items()}


if __name__ == "__main__":
    scores = {"blue": 3.0, "cloudy": 2.0, "green": 0.5}  # "The sky is ..."
    for temp in (0.2, 1.0, 2.0):
        probs = softmax(scores, temp)
        print(temp, {t: round(p, 3) for t, p in probs.items()})
