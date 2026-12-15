# Wikipedia distractor passage review

[Passage review overview](../README.md)

Snapshot `1f7bda6cda98b1ef-269500` covers 269,500 of 1,202,605 Bison decisions. Rates cover 2,566 questions with all eight distractors screened. Each passage is counted once per question, even when multiple training windows match it.

Qwen3-Embedding-8B retrieved five training windows per evaluation window. The raw screen includes Bison SAME and PARTIAL. The selected set includes all SAME and only PARTIAL above 0.80 confidence. AI reviewers estimated the fraction of specific facts shared relative to the window with more claims. SAME starts at 90% and PARTIAL at 20%. Both count toward retained matches. DIFFERENT and UNCERTAIN are excluded. The estimates are qualitative and each new pair received one review.

Language | Complete questions | Raw flags | Selected | Retained | Question rate | Matched distractors | Passage rate
---|---:|---:|---:|---:|---:|---:|---:
bg | 1,500 | 1,235 | 838 | 783 | 52.20% | 1,793 / 12,000 | 14.94%
bn | 1,066 | 967 | 666 | 646 | 60.60% | 1,503 / 8,528 | 17.62%
TOTAL | 2,566 | 2,202 | 1,504 | 1,429 | 55.69% | 3,296 / 20,528 | 16.06%

Among the 2,566 complete questions, 56 have a SAME window and 1,373 have PARTIAL matches only. Another 20 have uncertain evidence without a retained pair. A window can cover only part of a passage. The figures describe overlap with published training text, regardless of the training label.

## Window pairs including incomplete questions

Bison | SAME | PARTIAL | DIFFERENT | UNCERTAIN
---|---:|---:|---:|---:
SAME | 57 | 115 | 0 | 0
PARTIAL | 1 | 5693 | 259 | 43

## Effect of counting multiple distractors

The table averages uniformly over every subset of the indicated size within each question. It uses the observed number of retained distractors per question and requires no independence assumption.

Distractors per question | Expected share with a match
---:|---:
1 | 16.06%
2 | 26.90%
3 | 34.80%
4 | 40.84%
5 | 45.63%
6 | 49.57%
7 | 52.87%
8 | 55.69%

[Window pairs and evidence](pairs.csv) · [Query counts](queries.csv) · [Summary](summary.csv) · [Sensitivity](sensitivity.csv)

## Side-by-side passages

Each page lists the evaluation and training window IDs and the first matching training source. [All training source locations](sources.csv) are keyed by training window ID. Shared pairs appear under each applicable question.

- bg · complete · [1](bg-complete-1.md) [2](bg-complete-2.md) [3](bg-complete-3.md) [4](bg-complete-4.md) [5](bg-complete-5.md) [6](bg-complete-6.md) [7](bg-complete-7.md) [8](bg-complete-8.md) [9](bg-complete-9.md) [10](bg-complete-10.md) [11](bg-complete-11.md) [12](bg-complete-12.md) [13](bg-complete-13.md) [14](bg-complete-14.md) [15](bg-complete-15.md) [16](bg-complete-16.md) [17](bg-complete-17.md) [18](bg-complete-18.md) [19](bg-complete-19.md) [20](bg-complete-20.md) [21](bg-complete-21.md) [22](bg-complete-22.md)
- bn · incomplete · [1](bn-incomplete-1.md)
- bn · complete · [1](bn-complete-1.md) [2](bn-complete-2.md) [3](bn-complete-3.md) [4](bn-complete-4.md) [5](bn-complete-5.md) [6](bn-complete-6.md) [7](bn-complete-7.md) [8](bn-complete-8.md) [9](bn-complete-9.md) [10](bn-complete-10.md) [11](bn-complete-11.md) [12](bn-complete-12.md) [13](bn-complete-13.md) [14](bn-complete-14.md) [15](bn-complete-15.md) [16](bn-complete-16.md) [17](bn-complete-17.md) [18](bn-complete-18.md) [19](bn-complete-19.md) [20](bn-complete-20.md)
- sr · incomplete · [1](sr-incomplete-1.md)
