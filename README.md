# Chopper training data overlap with MTEB

This independent audit compares [Chopper 0.31B’s published training data](https://huggingface.co/datasets/wiiiktor/chopper_demo) with MTEB evaluation questions and passages. It covers ten tasks for questions and nine for semantic passage overlap.

- **Question overlap.** Of 41,276 questions, **392 (0.95%)** matched training data. A training question asked for the same information in 178 cases. In the other 214, a training example supplied the requested fact while asking a different question.
- **Passage overlap.** Of 35,368 questions across nine tasks, **11,367 (32.14%)** had a match in a relevant passage. Including distractors and unjudged candidates raised the count to **26,702 (75.50%)**. Of these, 2,122 had a near-complete window match and 24,580 had partial matches only.

<a id="question-results-by-evaluation-set"></a>
<a id="question-overlap"></a>
<a id="passage-overlap"></a>

## Results by task

Each column counts distinct questions within a task and language. The last column includes relevant passages. A question can appear in multiple columns.

| MTEB task | Questions | Question or answer fact | Relevant passage | Any reviewed passage |
|---|---:|---:|---:|---:|
| [WikipediaRerankingMultilingual](docs/wikipedia/README.md) | 24,000 | 110 (0.46%) | 6,659 (27.75%) | 18,252 (76.05%) |
| T2Reranking | 5,908 | 2 (0.03%) | — | — |
| StackOverflowDupQuestions | 2,992 | 0 (0.00%) | 51 (1.70%) | 745 (24.90%) |
| AlloprofReranking | 2,316 | 17 (0.73%) | 1,185 (51.17%) | 2,232 (96.37%) |
| VoyageMMarcoReranking | 2,048 | 36 (1.76%) | 738 (36.04%) | 1,948 (95.12%) |
| [RuBQReranking](docs/rubq/README.md) | 1,551 | 139 (8.96%) | 941 (60.67%) | 1,469 (94.71%) |
| [HotpotQAHardNegatives](docs/hotpotqa/README.md) | 1,000 | 47 (4.70%) | 865 (86.50%) | 1,000 (100.00%) |
| HotpotQA-PLHardNegatives | 1,000 | 40 (4.00%) | 879 (87.90%) | 879 (87.90%) |
| AskUbuntuDupQuestions | 361 | 0 (0.00%) | 29 (8.03%) | 86 (23.82%) |
| SyntecReranking | 100 | 1 (1.00%) | 20 (20.00%) | 91 (91.00%) |

AI reviewers compared passage windows across languages. Reviewers divide the number of shared facts by the larger of the two fact counts. Partial matches score from 20% to under 90%, and near-complete matches score at least 90%. Shared facts alone do not establish that the model saw the evaluation label or gained a scoring advantage.

Candidate pools differ by task. English HotpotQA includes unjudged passages from the UIBK top 100. Polish HotpotQA covers relevant passages only. Dashes mark the skipped T2 semantic scan. The passage totals count questions across tasks, with each language version counted separately.

[Question examples](docs/questions.md) · [Wikipedia by language](docs/wikipedia/passages/README.md) · [Eight other tasks and 175,719 passage decisions](docs/passage_review/README.md)

## English HotpotQA scoring

The [earlier scoring experiment](docs/hotpotqa/README.md#hotpotqa-scores-after-excluding-flagged-questions) used normalized text matches in relevant passages (604 questions) and question matches (47 questions). Their union covered 606 questions. The pipeline scored **0.8718 NDCG@10** on all 1,000 questions and **0.8565** on the remaining 394. The later semantic review in the table did not change those exclusions.

## Training data

We built [two partially decontaminated datasets](docs/datasets.md) from the same 211,577 training rows. Dropping every affected row leaves **103,649 rows**. Removing flagged negatives where the training labels remain valid preserves **180,575 rows**. Both versions use evidence from all ten tasks. The published filters include the Wikipedia semantic review and predate the eight additional passage reviews.

## Wikipedia retraining results

On all 24,000 questions, the released checkpoint scored **0.964663 MAP@1000**. Our full-data reproduction scored **0.956616**, targeted pruning scored **0.958583**, and size-matched random pruning scored **0.960923**. The dropped and keep-flagged variants scored **0.958902** and **0.957246**, respectively. With one seed per variant, the effect on the released model remains uncertain.

[All six checkpoints and subgroup scores](docs/retraining.md) · [Download CSV](docs/wikipedia/retraining.csv)

## Methods and data

[Reproduce the audit](REPRODUCING.md) · [Question review](docs/questions.md#how-the-question-review-worked) · [Passage scan](docs/passages.md)
