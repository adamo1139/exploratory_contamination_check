# Chopper training data overlap with MTEB

This independent audit compares [Chopper 0.31B](https://huggingface.co/wiiiktor/chopper-0.31B)’s [published training data](https://huggingface.co/datasets/wiiiktor/chopper_demo) with evaluation questions and passages from ten MTEB tasks.

<a id="question-results-by-evaluation-set"></a>

## Question overlap

**392 of 41,276 questions (0.95%)** had a reviewed match. For **178**, a training question asked for the same information, often in another language. For the other **214**, a training example supplied the requested fact while asking a different question.

[Results by task and examples](docs/questions.md) · [RuBQ](docs/rubq/README.md) · [Wikipedia](docs/wikipedia/README.md)

## Passage overlap

Each row counts questions with at least one matching passage. The checks overlap, so the counts cannot be added.

| Evaluation set | What matched in training | Questions |
|---|---|---:|
| [Wikipedia · all 16 languages](docs/wikipedia/passages/positives/README.md) | Relevant passage with partial or near-complete factual overlap | **3,120 / 24,000 (13.00%)** |
| [Wikipedia · eight languages and part of Hindi](docs/wikipedia/passages/README.md) | Relevant passage or any of eight distractors with factual overlap | **6,661 / 12,419 (53.64%)** |
| [HotpotQA · English](docs/hotpotqa/README.md) | Relevant passage with the same text after title removal and normalization | **604 / 1,000 (60.40%)** |

The 53.64% rate covers only Wikipedia questions with all nine passages screened. Across all 16 languages, **8,204 of 24,000 questions (34.18%)** have a passage match so far. Distractor screening is still in progress.

On English HotpotQA, **606 questions** had a question or passage match. Our [reranking pipeline](docs/hotpotqa/README.md#hotpotqa-scores-after-excluding-flagged-questions) scored **0.8718 NDCG@10** on all 1,000 questions and **0.8565** on the remaining 394.

## Methods and data

[Reproduce the audit](REPRODUCING.md) · [Question review](docs/questions.md#how-the-question-review-worked) · [Passage scan](docs/passages.md) · [Planned retraining experiment](docs/retraining.md)
