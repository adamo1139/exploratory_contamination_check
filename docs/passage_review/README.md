# Passage review results

Of 175,719 reviewed passage pairs, 152,287 were rated SAME or PARTIAL. Across these eight tasks, 8,450 of 11,368 questions had at least one such match. Candidate pools differ across tasks.

SAME, PARTIAL, DIFFERENT and UNCERTAIN count passage pairs. Relevant, Negative and Unjudged count questions with a SAME or PARTIAL match in that role. Counts of questions use distinct language and query ID combinations within that benchmark. A question can have a match in several passage roles. The final column counts it once.

| Benchmark | Pairs reviewed | SAME | PARTIAL | DIFFERENT | UNCERTAIN | Relevant | Negative | Unjudged | Questions with overlap / evaluated |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| AlloprofReranking | 7,385 | 0 | 6,495 | 886 | 4 | 1,185 | 2,186 | 0 | 2,232 / 2,316 |
| AskUbuntuDupQuestions | 213 | 0 | 143 | 48 | 22 | 29 | 66 | 0 | 86 / 361 |
| RuBQReranking | 29,480 | 29 | 25,280 | 3,859 | 312 | 941 | 1,451 | 0 | 1,469 / 1,551 |
| StackOverflowDupQuestions | 1,816 | 13 | 1,446 | 102 | 255 | 51 | 730 | 0 | 745 / 2,992 |
| SyntecReranking | 43 | 0 | 24 | 18 | 1 | 20 | 89 | 0 | 91 / 100 |
| VoyageMMarcoReranking | 44,409 | 116 | 40,171 | 3,956 | 166 | 738 | 1,947 | 0 | 1,948 / 2,048 |
| HotpotQAHardNegatives | 89,085 | 18,347 | 57,049 | 13,607 | 82 | 865 | 0 | 1,000 | 1,000 / 1,000 |
| HotpotQA-PLHardNegatives | 3,288 | 931 | 2,243 | 113 | 1 | 879 | 0 | 0 | 879 / 1,000 |

## Scope

The queues include all Bison SAME decisions and Bison PARTIAL decisions with confidence at least 0.50 from the [selected snapshots](snapshots.json). Reviewers compared substantive claims across translations and paraphrases, dividing the number of shared claims by the larger claim count. SAME requires at least 90%, PARTIAL at least 20% and less than 90%, and DIFFERENT less than 20%. UNCERTAIN is excluded from overlap counts. These are AI assessments of retrieved windows. Shared facts alone do not establish benchmark leakage or a score advantage.

English HotpotQA includes retrieved top-100 candidates without relevance judgments. Polish HotpotQA covers relevant passages only. Wikipedia was reviewed separately and T2 was skipped.

The [passage scan](../passages.md) retrieved five training windows per evaluation window with Qwen3-Embedding-8B. Each decision identifies the task, snapshot and two window IDs. The question file lists questions with Bison candidates, including candidates the reviewers rejected.

[Pair decisions and reasons](decisions.csv) · [Counts by tier](summary.csv) · [Question IDs with candidates](candidate_queries.csv) · [Coverage by role](coverage.csv)
