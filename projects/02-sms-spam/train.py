from data_utils import load_messages
from collections import Counter
from sklearn.model_selection import train_test_split

messages, labels = load_messages()
print("Ready to split:", len(messages), "messages and", len(labels), "labels")

train_messages, test_messages, train_labels, test_labels = train_test_split(
    messages,
    labels,
    test_size=0.2,
    random_state=42,
    stratify=labels,
)

print("Training:", len(train_messages), Counter(train_labels))
print("Test:", len(test_messages), Counter(test_labels))
