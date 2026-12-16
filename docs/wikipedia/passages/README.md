# Wikipedia passage review

The 269,500-decision snapshot covers all relevant passages in WikipediaRerankingMultilingual. Distractor screening is still in progress.

| Scope | Questions with matches | Individual passages with matches | Evidence |
|---|---:|---:|---|
| Relevant passages, all 16 languages | 3,120 / 24,000 (13.00%) | 3,120 / 24,000 (13.00%) | [Browse by language](positives/README.md) |
| Distractors, Bulgarian and part of Bengali | 1,429 / 2,566 (55.69%) | 3,296 / 20,528 (16.06%) | [Browse by language](negatives/README.md) |

Of the 2,566 questions with all nine passages screened, 42 matched only through their relevant passage, 1,101 only through distractors and 328 through both. Together these account for **1,471 questions (57.33%)**. The remaining 1,095 had no retained match under this screen.

Of the 3,120 questions with a relevant passage match, 24 had at least one window rated `SAME`. The remaining 3,096 had only `PARTIAL` matches. The distractor subset covers 1,500 Bulgarian and 1,066 Bengali questions.

## Preview

* [Norwegian relevant passage about Agamemnon at Aulis](positives/no-complete-2.md#test_query27--apositive_test_query27_00000--same). The accounts share the sequence of events and the explanations attributed to Aeschylus and Sophocles.
* [Bengali distractor about the composition of Earth’s crust](negatives/bn-complete-6.md#test_query35--negative_test_query35_00005--same). Compare the rock types and percentages.

## Reading the evidence

Each role has a table of results and links to the original passage windows side by side. The CSVs provide window IDs, confidence scores, decisions, reasons and training source locations. Join the training window ID in `pairs.csv` to `chunk` in `sources.csv`. The two role tables share two window pairs, giving **11,620 distinct reviewed pairs** across 5,454 relevant and 6,168 distractor pairs.

In the [passage pipeline](../../passages.md), Qwen3-Embedding-8B retrieved five training windows for each evaluation window. Bison screened the resulting pairs. Reviewers checked all Bison `SAME` pairs and `PARTIAL` pairs with confidence above 0.80. They estimated the share of specific claims common to both windows relative to the window with more claims. At least 90% qualified as `SAME`, 20% to under 90% as `PARTIAL`, and below 20% as `DIFFERENT`. Unclear cases were marked `UNCERTAIN`. Only the first two categories count toward overlap.

The review carried forward 3,331 earlier decisions. GPT-6.2 Sol reviewers assessed the 8,289 new pairs, with one AI judgment per pair. These qualitative decisions can vary, especially for short or truncated windows. A match can cover part of a passage and does not establish exposure to the same question or relevance label.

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
