# Sequence Modeling

Sequence modeling preserves ordering and temporal context across variable-length text and time-series inputs where independent tabular assumptions fail.

## Key Concepts

- Word-to-index vocabularies, tokenization, and sequence padding
- Dense embedding lookups versus one-hot sparse encodings
- Timestep unrolling, recurrent weight sharing, and `tanh` hidden-state transitions
- Manual step-by-step RNN state calculation paired with Keras `SimpleRNN` models
- Long Short-Term Memory (`LSTM`) networks for long-range sentiment classification

## Practical Focus

Building sequence understanding progressively—from dataset creation, manual hidden-state math, and embedding dimensions to complete Keras RNN and IMDB LSTM classifiers.

<!-- implementations:start -->
<!-- implementations:end -->

[Back to README](../README.md) · [Learning Roadmap](../ROADMAP.md) · [Engineering Progress](../PROGRESS.md)
