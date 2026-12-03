# Concepts I am learning

- **Tokenization:** splits text into tokens and maps each token to an ID. The ID identifies a token; it is not its probability.
- **Attention mask:** marks real input tokens (1) and padding tokens (0) so padding is ignored where appropriate.
- **Batching and dynamic padding:** process several inputs together, padding each batch only to its longest input.
- **Inference:** use trained model weights to calculate predictions for new input. Training changes the weights; inference does not.
- **Evaluation:** measure performance on held-out examples, rather than judging a model only by a few hand-picked outputs.

These are study notes and will grow alongside the projects.
