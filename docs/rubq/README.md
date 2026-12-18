# RuBQReranking cross-language contamination review

The question review identified **139 of 1,551 Russian evaluation questions (8.96%)** with a semantic or factual match in the published Chopper training data. **89 questions (5.74%)** had an equivalent training question. Shared facts added **50 more questions (3.22%)**.

The 199 reviewed pairs map to **284 distinct training rows** across the three training stages. [Both filtered datasets](../datasets.md) remove all 284. The full-text check found no matching relevant passage bodies.

The separate [semantic passage review](../passage_review/README.md) found overlap for **1,469 of 1,551 questions (94.71%)**. Of these, 18 had a match only in a relevant passage, 528 only in distractors and 923 in both. For 31 questions, at least one window shared 90% or more of its factual claims under the review rubric. The remaining 1,438 had partial matches only. This later review did not change the published training filters.

[Side-by-side questions with English translations](matches.md) · [199 matches with training evidence](matches.csv) · [All 999 screening decisions](screen.csv)

| Overlap | Evaluation–training pairs | Distinct evaluation questions |
|---|---:|---:|
| Equivalent questions | 122 | 89 |
| Shared facts, including reversed questions | 77 | 61 |
| **Combined** | **199** | **139** |

Eleven questions appear in both rows. We count each evaluation ID once, even when several training questions match it. For example, two training questions ask for California’s capital and both match the same Russian query.

## What counted

- **Equivalent** includes translations, paraphrases and indirect clues that resolve to the same core question. A recorded answer can be stale or incorrect and the question still counts. For example, both sides of `test_query38` ask for Nigeria’s capital.
- **Reversed** covers 43 pairs that exchange a clue and the requested answer. One evaluation question asks which country the Romans called Caledonia. Training asks for the Roman name for Scotland.
- **QA fact** covers 12 other pairs where the training question and answer together give a core answer fact.
- **Passage fact** covers 22 pairs where a retained training passage supplies a key detail. For example, the evaluation asks which country hosted the 2002 Winter Olympics. The recorded training answer gives Salt Lake City and the passage names the United States.

The last three categories make up the 77 shared-fact pairs. Partial, unresolved and unmatched pairs are excluded. The initial screening used the original questions, recorded training answers and selected training passages. The reviewer could see Bison’s judgments. Some long texts were shortened during screening. Agreement with evaluation passages and reference answers was not checked.

## Review coverage

The [MTEB pipeline](../mteb.md) used the [RuBQReranking test split](https://huggingface.co/datasets/mteb/RuBQReranking/tree/f2eac2f1f82445938af650c2a285a34dd77a16eb) and 136,977 Chopper training question groups. Qwen3-Embedding-8B and KaLM-Embedding-Gemma3-12B each retrieved five candidates per query. Their union contained 11,963 distinct pairs.

Bison finished all RuBQ pairs by the 71,000-request snapshot of the nine-board run. The review included all 919 SAME and 80 UNCERTAIN pairs. It retained 198 SAME pairs and one UNCERTAIN pair. The 10,964 DIFFERENT pairs and candidates outside the top-five union were not reviewed. The false-negative rate is unknown.

To reproduce the counts, group `matches.csv` by `query_id`. Use the `screen` column to separate Equivalent from the three shared-fact categories. Join to `screen.csv` on both `query_id` and `train_id` to inspect the original Bison verdict and encoder ranks.
