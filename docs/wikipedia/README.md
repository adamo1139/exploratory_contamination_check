# WikipediaRerankingMultilingual review

We compared Chopper’s published training data with **24,000 questions and 216,000 passages** across 16 languages. Each question has one relevant passage and eight distractors.

| What matched | Distinct questions | Share |
|---|---:|---:|
| [Equivalent question or shared answer fact](#question-review) | 110 | 0.46% |
| [Relevant passage](passages/README.md) | 6,659 | 27.75% |
| [At least one distractor](passages/README.md) | 17,841 | 74.34% |
| [Any passage](passages/README.md#results-by-language) | 18,252 | 76.05% |
| **Question or passage** | **18,253** | **76.05%** |

The two semantic reviews overlap on 109 questions. Joining the [retained question pairs](combined.csv) and [passage counts](passages/queries.csv) by language and query ID gives one additional question beyond the passage review. The [eight-word sequence check](passages/README.md#eight-word-sequence-overlap-in-all-passages) is reported separately.

## Retraining results

We kept all 24,000 questions and all nine candidates per question. Our full-data retraining scored **0.956616 MAP@1000**, compared with **0.958583** after targeted pruning and **0.957246** when we kept every flagged training row and trimmed only unflagged rows. The same 18,253 questions define the flagged group for every checkpoint.

[Six-model comparison and limitations](../retraining.md) · [Download CSV](retraining.csv)

## Passage review

**11,593** questions matched only through distractors, **411** only through the relevant passage and **6,248** through both. At passage level, 61,642 of 216,000 passages (28.54%) contained a matching window.

AI reviewers compared 145,711 window pairs selected from 1,202,605 Bison decisions. They counted translations and paraphrases when at least 20% of the factual claims in the window with more claims were shared. **348 questions** had a near-complete window match (at least 90%). The other **17,904** had partial matches only.

The first pass covered all Bison `SAME` pairs and `PARTIAL` pairs with confidence ≥ 0.80. It identified 13,024 questions. Reviewing `PARTIAL` pairs from 0.50 up to 0.80 added 5,228. These are estimates of factual overlap. A matched window may be a small part of a passage.

[Side-by-side examples](passages/README.md#preview) · [Results and decisions by language](passages/README.md#results-by-language) · [Passage methodology](../passages.md) · [Training data variants](../datasets.md)

## Question review

The review identified **137 matching pairs across 110 of 24,000 evaluation questions (0.46%)**. The first two passes covered 85 distinct questions. The Luna follow-up added 25 more. Questions are counted by language and query ID.

| Review | Pairs retained | Distinct questions | Evidence |
|---|---:|---:|---|
| [Equivalent questions](Equivalent.md) | 41 | 25 | [CSV](equivalent.csv) |
| [Additional factual overlap](facts.md) | 68 | 61 | [CSV](facts.csv) |
| [Luna follow-up](luna_review.md) | 28 | 28 | [Decisions](luna_review.csv) |

The [first pass](../wikipedia_screen.csv) covered 4,462 pairs across 3,062 questions. It included all 4,324 pairs marked SAME by Qwen or Bison and 138 sampled pairs with at least one UNCERTAIN and no SAME. Pairs marked DIFFERENT by both judges were outside this review.

I screened questions and answers in batches, using shortened training text for most rows. I checked retained matches and selected difficult cases against their original questions and source material. I had seen some previous verdicts. The [second pass](../wikipedia_facts.csv) examined all 148 partial and 101 reversed pairs for answer facts.

## Overlap with the earlier Luna screening

The [combined list](combined.csv) contains 160 distinct pairs across 133 evaluation questions. Each pair is keyed by evaluation language, query ID and training ID. The `luna_pair` column points to the numbered examples in the [Luna report](../../matches.md).

This comparison uses the 109 matches from the first two passes and the 68 original Luna candidates, before the follow-up.

| Where the item appears | Pairs | Distinct evaluation questions |
|---|---:|---:|
| Both lists | 17 | 20 |
| Retained matches only | 92 | 65 |
| Luna candidates only | 51 | 48 |

The columns compare pairs and questions independently. Luna examples [35](../../matches.md#pair-35), [51](../../matches.md#pair-51) and [53](../../matches.md#pair-53) share an evaluation question with a retained match but use a different training item.

Of the 51 additional Luna candidates, the later review classified five as partial, four as mismatches and one as unsupported. I reviewed the [remaining 41 pairs](luna_review.md) against the original questions, answers and passages. Three training questions or answers supplied a core answer fact and 25 retained passages supplied one. Ten pairs were partial and three unsupported. Of the 28 retained pairs, 25 had questions in different languages. The three pairs linked above account for the difference between 28 retained pairs and 25 new evaluation questions.

Filter `combined.csv` on `retained_pair=True` for all 137 matches. The `retained_query` flag means at least one pair for that evaluation question was retained. The `luna_followup` and `luna_reason` columns preserve the additional decisions.

## Reproduce the question reports

After running the [judge comparison](../decontaminator.md) with the original sampling settings, run these commands from the repository root with CHOPPER_DATA pointing to the training data directory.

```bash
run=results/bison/4ab9f49efbd28d68
python reviews/review_candidates.py "$run" --annotations docs/wikipedia_screen.csv
python reviews/review_facts.py "$run/review"
```

The scripts join the saved annotations to the original records and write the reports under `$run/review`. The published evidence files cover the 41 equivalent pairs and all 249 second-pass pairs.

With the original `results/luna_review.csv` and `results/questions.json` available, run `python reviews/deduplicate_wikipedia.py` to recreate the combined list and follow-up report from the published reports and [follow-up annotations](luna_review.csv).
