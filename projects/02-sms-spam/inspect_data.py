from collections import Counter
from pathlib import Path

counts = Counter()
data_file = (
    Path(__file__).resolve().parents[2]
    / "data"
    / "sms+spam+collection"
    / "SMSSpamCollection"
)
with data_file.open(encoding="latin-1") as messages:
    for row in messages:
        label, message = row.rstrip("\n").split("\t", 1)
        counts[label] += 1

print(counts)
