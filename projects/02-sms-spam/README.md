# SMS Spam Detector

## Goal
Given a text message, the model will predict a spam message or not I’ll check whether it works by giving it labelled messages it hasnt seen before during training and compare it to its predictions, with the correct labels.

## Dataset inspection

Source: [UCI SMS Spam Collection](https://archive.ics.uci.edu/dataset/228/sms+spam+collection)

| Label | Number of messages |
| --- | ---: |
| Ham (not spam) | 4,827 |
| Spam | 747 |

The dataset contains many more ham messages than spam messages. Therefore, accuracy alone may give a misleading picture of how well the model catches spam.

## Data split

I loaded the message text and its `spam` or `ham` label, then reserved 20% of the dataset for testing. I used a stratified split so both sets have a similar label balance, and `random_state=42` so the split is repeatable.

| Set | Total | Ham | Spam |
| --- | ---: | ---: | ---: |
| Training | 4,459 | 3,861 | 598 |
| Test | 1,115 | 966 | 149 |

The model will learn from the training set. I will use the held-out test set to check how well it predicts messages it has not seen during training.

## Current status

Data loading and splitting are complete. Model training and evaluation are next.