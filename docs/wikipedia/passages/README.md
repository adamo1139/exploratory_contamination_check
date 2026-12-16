# Wikipedia passage review

Across all 16 languages, **18,252 of 24,000 questions (76.05%)** had a reviewed match in at least one of their nine passages. Of these, **348** had a near-complete match in at least one window and **17,904** had only partial matches.

| Where a match appeared | Questions |
|---|---:|
| Relevant passage only | 411 |
| Distractors only | 11,593 |
| Both | 6,248 |
| Neither | 5,748 |

Counting individual passages, 6,659 of 24,000 relevant passages and 54,983 of 192,000 distractors matched. That gives **61,642 of 216,000 passages (28.54%)**. A question has eight opportunities for a distractor match. A match can cover part of a passage and does not establish exposure to the same question or relevance label.

## Results by language

Each language has 1,500 questions. The first pass included all Bison `SAME` pairs and `PARTIAL` pairs with confidence ≥ 0.80. The second pass covered `PARTIAL` pairs with confidence ≥ 0.50 and < 0.80. **Added** counts questions first matched in the second pass. Relevant and distractor columns include both passes and can overlap.

| Language | First pass | Added | Relevant | Distractor | Either | Rate |
|---|---:|---:|---:|---:|---:|---:|
| [bg](medium/bg.csv) | 801 | 281 | 397 | 1,050 | 1,082 | 72.13% |
| [bn](medium/bn.csv) | 915 | 351 | 508 | 1,234 | 1,266 | 84.40% |
| [cs](medium/cs.csv) | 804 | 314 | 356 | 1,102 | 1,118 | 74.53% |
| [da](medium/da.csv) | 791 | 297 | 416 | 1,060 | 1,088 | 72.53% |
| [de](medium/de.csv) | 691 | 413 | 329 | 1,079 | 1,104 | 73.60% |
| [en](medium/en.csv) | 794 | 346 | 377 | 1,105 | 1,140 | 76.00% |
| [fa](medium/fa.csv) | 829 | 344 | 466 | 1,150 | 1,173 | 78.20% |
| [fi](medium/fi.csv) | 808 | 293 | 383 | 1,084 | 1,101 | 73.40% |
| [hi](medium/hi.csv) | 813 | 380 | 480 | 1,163 | 1,193 | 79.53% |
| [it](medium/it.csv) | 793 | 342 | 380 | 1,112 | 1,135 | 75.67% |
| [nl](medium/nl.csv) | 789 | 346 | 389 | 1,114 | 1,135 | 75.67% |
| [no](medium/no.csv) | 797 | 321 | 440 | 1,090 | 1,118 | 74.53% |
| [pt](medium/pt.csv) | 833 | 303 | 418 | 1,107 | 1,136 | 75.73% |
| [ro](medium/ro.csv) | 857 | 322 | 454 | 1,164 | 1,179 | 78.60% |
| [sr](medium/sr.csv) | 889 | 282 | 464 | 1,144 | 1,171 | 78.07% |
| [sv](medium/sv.csv) | 820 | 293 | 402 | 1,083 | 1,113 | 74.20% |
| **Total** | 13,024 | 5,228 | 6,659 | 17,841 | 18,252 | 76.05% |

[All tier summaries](summary.csv) · [Per-question counts](queries.csv) · [First-pass relevant passages](positives/README.md) · [First-pass distractors](negatives/README.md)

The language links download second-pass CSVs. Each pair appears under its first language in alphabetical order. Nine pairs have references in multiple languages. The `references` field lists every language, query ID, passage ID and role. Join `train_window` to `chunk` in [training sources](medium/sources.csv). In the text columns, line breaks are represented by `\n` and `\r`.

In `queries.csv`, the high, medium, SAME, PARTIAL, relevant and distractors columns count distinct passages per question within each category. A passage can match in both tiers or have windows with both verdicts. The added column is 1 only for questions first matched in the second pass.

## Preview

* [Norwegian relevant passage about Agamemnon at Aulis](positives/no-complete-2.md#test_query27--apositive_test_query27_00000--same). The accounts share the sequence of events and the explanations attributed to Aeschylus and Sophocles.
* [Bengali distractor about the composition of Earth’s crust](negatives/bn-complete-14.md#test_query35--negative_test_query35_00005--same). Compare the rock types and percentages.

## Review procedure

Qwen3-Embedding-8B retrieved five training windows per distinct evaluation window. Bison screened 1,202,605 pairs. The [passage pipeline](../../passages.md) selected **145,711 distinct pairs** for AI review across two passes. The first pass includes 28 Bison `SAME` pairs with confidence at or below 0.50. Pairs outside the selection did not receive a final review.

| Pass | Reviewed pairs | SAME | PARTIAL | DIFFERENT | UNCERTAIN |
|---|---:|---:|---:|---:|---:|
| First | 52,290 | 379 | 49,779 | 1,964 | 168 |
| Second | 93,421 | 58 | 76,807 | 16,513 | 43 |

Reviewers estimated the fraction of claims shared across the two windows relative to the window with more claims. Translations and paraphrases qualify. At least 90% qualified as `SAME`, 20% to under 90% as `PARTIAL`, and below 20% as `DIFFERENT`. Unclear cases were marked `UNCERTAIN`. Only the first two labels count toward overlap. These qualitative decisions can vary, particularly for truncated passages. Bison confidence measures confidence in a label, not the fraction of shared claims.

The first-pass reports share two pairs across roles. Deduplicate by evaluation and training window IDs when joining the reports. For question counts use language and query ID together.

## Eight-word sequence overlap in all passages

We reproduced the [author’s 8-gram check](https://github.com/wiiiktor/chopper_demo/blob/0f7880fd82efdb219fff69ae5fb2d3008be16e71/scripts/rr/mteb_submission/leak_check.py) using training stages 1 and 3. A passage qualifies when at least half of its distinct eight-word sequences occur anywhere in those training passages. Our [lexical scan](../../README.md) confirms the 43 relevant passages reported in [MTEB results PR #870](https://github.com/embeddings-benchmark/results/pull/870).

| Evaluation role | Passages meeting the threshold | Distinct questions |
|---|---:|---:|
| Relevant | 43 of 24,000 | 43 |
| Distractor | 340 of 192,000 | 137 |
| Either | 383 of 216,000 | 144 |

Counting each language and question ID once, 36 questions had matches in both roles. Including distractors adds **101 questions** to the 43 identified through relevant passages alone, bringing the total to **144 of 24,000 (0.60%)**.

The PR gives an approximate upper bound of 0.002 NDCG. Counting only the 43 questions with relevant matches gives 43 / 24,000 ≈ 0.0018. If only the 144 questions flagged by this check could change, and each question’s NDCG could change by at most 1, the corresponding upper bound on the change in mean NDCG would be **0.006**. This calculation does not estimate the actual effect or cover overlap missed by the lexical scan.

The lexical and semantic checks can flag the same questions. Their counts cannot be added.

[Earlier 87,000-decision review](87000/README.md) · [Return to the audit](../../../README.md#passage-overlap)
