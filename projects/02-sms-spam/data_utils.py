from pathlib import Path


def load_messages():
    data_file = (
        Path(__file__).resolve().parents[2]
        / "data"
        / "sms+spam+collection"
        / "SMSSpamCollection"
    )

    messages = []
    labels = []

    with data_file.open(encoding="latin-1") as file:
        for row in file:
            label, message = row.rstrip("\n").split("\t", 1)
            messages.append(message)
            labels.append(label)

    return messages, labels
