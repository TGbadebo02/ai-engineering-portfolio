from data_utils import load_messages
from collections import Counter
from sklearn.model_selection import train_test_split
from datasets import Dataset, DatasetDict
from transformers import AutoTokenizer

messages, labels = load_messages()
print("Ready to split:", len(messages), "messages and", len(labels), "labels")

train_messages, test_messages, train_labels, test_labels = train_test_split(
    messages,
    labels,
    test_size=0.2,
    random_state=42,
    stratify=labels,
)

label_to_id = {"ham": 0, "spam": 1}

sms_data = DatasetDict(
    {
        "train": Dataset.from_dict(
            {
                "text": train_messages,
                "label": [label_to_id[label] for label in train_labels],
            }
        ),
        "test": Dataset.from_dict(
            {
                "text": test_messages,
                "label": [label_to_id[label] for label in test_labels],
            }
        ),
    }
)

print("Training:", len(train_messages), Counter(train_labels))
print("Test:", len(test_messages), Counter(test_labels))
print(sms_data)
print(sms_data["train"][0])

tokenizer = AutoTokenizer.from_pretrained("distilbert/distilbert-base-uncased")
sample_text = sms_data["train"][0]["text"]
encoded_sms = tokenizer(sample_text)
print("Tokenized SMS:", encoded_sms)


def tokenize_messages(batch):
    return tokenizer(batch["text"], truncation=True)


tokenized_sms_data = sms_data.map(tokenize_messages, batched=True)
print("Tokenized dataset:", tokenized_sms_data)
