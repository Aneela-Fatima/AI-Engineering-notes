"""Builds zero-shot and few-shot prompts. No API key needed."""


def zero_shot(review: str) -> str:
    return (
        "Classify the review as positive or negative. Reply with one word.\n"
        f"<review>{review}</review>"
    )


def few_shot(review: str) -> str:
    examples = [("I loved it", "positive"), ("Waste of money", "negative")]
    shots = "\n".join(f"Review: {r}\nLabel: {l}" for r, l in examples)
    return f"Classify each review.\n{shots}\nReview: {review}\nLabel:"


if __name__ == "__main__":
    text = "The battery dies too fast"
    print(zero_shot(text), few_shot(text), sep="\n\n---\n\n")
