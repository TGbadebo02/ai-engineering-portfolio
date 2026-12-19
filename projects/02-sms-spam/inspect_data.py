from collections import Counter

from data_utils import load_messages

messages, labels = load_messages()
print("Total messages:", len(messages))
print(Counter(labels))
