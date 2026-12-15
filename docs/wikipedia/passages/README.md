# Wikipedia passage review

The 269,500-decision snapshot covers all relevant passages in WikipediaRerankingMultilingual. Distractor screening is still in progress.

| Scope | Questions with matches | Individual passages with matches | Evidence |
|---|---:|---:|---|
| Relevant passages, all 16 languages | 3,120 / 24,000 (13.00%) | 3,120 / 24,000 (13.00%) | [Browse by language](positives/README.md) |
| Distractors, Bulgarian and part of Bengali | 1,429 / 2,566 (55.69%) | 3,296 / 20,528 (16.06%) | [Browse by language](negatives/README.md) |

Of the 2,566 questions with all nine passages screened, 42 matched only through their relevant passage, 1,101 only through distractors and 328 through both. Together these account for **1,471 questions (57.33%)**. The remaining 1,095 had no retained match under this screen.

## Preview

* [Norwegian relevant passage about Agamemnon at Aulis](positives/no-complete-2.md#test_query27--apositive_test_query27_00000--same). The accounts share the sequence of events and the explanations attributed to Aeschylus and Sophocles.
* [Bengali distractor about the composition of Earth’s crust](negatives/bn-complete-6.md#test_query35--negative_test_query35_00005--same). Compare the rock types and percentages.

## Reading the evidence

Each role has a table of results and links to the original passage windows side by side. The CSVs provide window IDs, confidence scores, decisions, reasons and training source locations. Join the training window ID in `pairs.csv` to `chunk` in `sources.csv`. The two role tables share two window pairs, giving **11,620 distinct reviewed pairs** across 5,454 relevant and 6,168 distractor pairs.

The [retrieval and screening pipeline](../../passages.md) used Qwen3-Embedding-8B and Bison. Reviewers checked all Bison `SAME` pairs and `PARTIAL` pairs with confidence above 0.80. They estimated the share of specific claims common to both windows relative to the window with more claims. At least 90% qualified as `SAME`, 20% to under 90% as `PARTIAL`, and below 20% as `DIFFERENT`. Unclear cases were marked `UNCERTAIN`. Only the first two categories count toward overlap.

The review carried forward 3,331 earlier decisions. GPT-6.2 Sol reviewers assessed the 8,289 new pairs, with one AI judgment per pair. These qualitative decisions can vary, especially for short or truncated windows. A match can cover part of a passage and does not establish exposure to the same question or relevance label.

[Earlier 87,000-decision review](87000/README.md) · [Return to the audit](../../../README.md#passage-overlap-in-wikipediarerankingmultilingual)
