# Sentiment experiment

## Question
Does changing the order of two contrasting opinions affect a sentiment model’s prediction?

## Results
| Review | Prediction | Score |
| --- | --- | --- |
| The food was great, but the service was awful. | NEGATIVE | 0.997 |
| The service was awful, but the food was great. | POSITIVE | 1.000 |

## My interpretation
Both reviews express the same positive and negative opinions, but reversing their order changed the model’s prediction. In these examples, the model favoured the sentiment after “but”. Two examples are not enough to conclude that this will always happen. The score of 1.000 is rounded; it does not mean the model is certainly correct.

## Real-world use and limitation
A business could use sentiment analysis to help sort customer reviews. However, a single positive or negative label can hide mixed feedback. Here, the customer liked the food but disliked the service, and both details could be useful to the business.