# Chopper training data overlap with MTEB

This independent audit compares [Chopper 0.31B](https://huggingface.co/wiiiktor/chopper-0.31B)’s [published training data](https://huggingface.co/datasets/wiiiktor/chopper_demo) with evaluation questions and passages from ten MTEB tasks.

<a id="question-results-by-evaluation-set"></a>

## Question overlap

**392 of 41,276 questions (0.95%)** had a reviewed match. For **178**, a training question asked for the same information, often in another language. For the other **214**, a training example supplied the requested fact while asking a different question.

[Results by task and examples](docs/questions.md) · [RuBQ](docs/rubq/README.md) · [Wikipedia](docs/wikipedia/README.md)

## Passage overlap

Across [eight tasks beyond Wikipedia](docs/passage_review/README.md), **4,708 of 11,368 questions (41.41%)** had a relevant passage with reviewed factual overlap. Including distractors and unjudged candidates raised the count to **8,450 (74.33%)**. Polish HotpotQA covered relevant passages only. T2 was excluded from the semantic passage review.

Each row counts questions with at least one matching passage. The checks overlap, so the counts cannot be added.

| Evaluation set | What matched in training | Questions |
|---|---|---:|
| [Wikipedia · all 16 languages](docs/wikipedia/passages/README.md) | Relevant passage with reviewed factual overlap | **6,659 / 24,000 (27.75%)** |
| [Wikipedia · all 16 languages](docs/wikipedia/passages/README.md) | Relevant passage or any of eight distractors with reviewed factual overlap | **18,252 / 24,000 (76.05%)** |
| [HotpotQA · English](docs/hotpotqa/README.md) | Relevant passage with the same text after title removal and normalization | **604 / 1,000 (60.40%)** |

Of the 18,252 Wikipedia questions, **348** had a near-complete passage window match and **17,904** had partial matches only. AI reviewers counted windows sharing at least 20% of the factual claims in the window with more claims. [Results by language and confidence tier](docs/wikipedia/passages/README.md#results-by-language)

On English HotpotQA, **606 questions** had a question or normalized relevant-passage match. Separately, [997 questions](docs/hotpotqa/README.md#uibk-top-100-candidates) had a normalized match among unjudged UIBK candidates. Using the original 606 exclusions, our [reranking pipeline](docs/hotpotqa/README.md#hotpotqa-scores-after-excluding-flagged-questions) scored **0.8718 NDCG@10** on all 1,000 questions and **0.8565** on the remaining 394.

## Training data

We built [two partially decontaminated datasets](docs/datasets.md) from the same 211,577 training rows. Dropping every affected row leaves **103,649 rows**. Removing flagged negatives where the training labels remain valid preserves **180,575 rows**. Both versions use evidence from all ten tasks. The published filters include the Wikipedia semantic review and predate the eight additional passage reviews.

## Wikipedia retraining results

On all 24,000 questions, the released checkpoint scored **0.964663 MAP@1000**. Our full-data reproduction scored **0.956616**, targeted pruning scored **0.958583**, and size-matched random pruning scored **0.960923**. Removing detected overlap preserved performance relative to our full-data run. With one seed per variant, the effect on the released model remains uncertain.

[All six checkpoints and subgroup scores](docs/retraining.md) · [Download CSV](docs/wikipedia/retraining.csv)

## Methods and data

[Reproduce the audit](REPRODUCING.md) · [Question review](docs/questions.md#how-the-question-review-worked) · [Passage scan](docs/passages.md)
