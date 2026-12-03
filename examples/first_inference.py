"""Run a pretrained sentiment classifier on a few example sentences."""

from transformers import pipeline


def main() -> None:
    classifier = pipeline(
        task="sentiment-analysis",
        model="distilbert/distilbert-base-uncased-finetuned-sst-2-english",
        device=-1,  # CPU; suitable for a MacBook without a dedicated GPU.
    )
    examples = [
        "The setup was straightforward and the result was useful.",
        "The instructions were confusing and I could not finish the task.",
    ]
    for sentence, result in zip(examples, classifier(examples)):
        print(f"{sentence}\n  {result['label']}: {result['score']:.3f}")


if __name__ == "__main__":
    main()
