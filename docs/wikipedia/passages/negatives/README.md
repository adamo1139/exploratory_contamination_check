# Wikipedia distractor passage review

Snapshot `1f7bda6cda98b1ef-697500` covers 697,500 of 1,202,605 Bison decisions. Rates cover 12,419 questions with all eight distractors screened. Each passage is counted once per question, even when multiple training windows match it.

Qwen3-Embedding-8B retrieved five training windows per evaluation window. The raw screen includes Bison SAME and PARTIAL. The selected set includes all SAME and only PARTIAL above 0.80 confidence. AI reviewers estimated the fraction of specific facts shared relative to the window with more claims. SAME starts at 90% and PARTIAL at 20%. Both count toward retained matches. DIFFERENT and UNCERTAIN are excluded. The estimates are qualitative and each new pair received one review.

Language | Complete questions | Raw flags | Selected | Retained | Question rate | Matched distractors | Passage rate
---|---:|---:|---:|---:|---:|---:|---:
bg | 1,500 | 1,235 | 838 | 783 | 52.20% | 1,793 / 12,000 | 14.94%
bn | 1,500 | 1,338 | 903 | 881 | 58.73% | 2,054 / 12,000 | 17.12%
cs | 1,500 | 1,199 | 807 | 781 | 52.07% | 1,663 / 12,000 | 13.86%
da | 1,500 | 1,146 | 782 | 763 | 50.87% | 1,628 / 12,000 | 13.57%
de | 1,500 | 1,156 | 683 | 662 | 44.13% | 1,147 / 12,000 | 9.56%
en | 1,500 | 1,217 | 779 | 754 | 50.27% | 1,466 / 12,000 | 12.22%
fa | 1,500 | 1,257 | 818 | 791 | 52.73% | 1,875 / 12,000 | 15.62%
fi | 1,500 | 1,185 | 813 | 777 | 51.80% | 1,682 / 12,000 | 14.02%
hi | 419 | 360 | 227 | 218 | 52.03% | 437 / 3,352 | 13.04%
TOTAL | 12,419 | 10,093 | 6,650 | 6,410 | 51.61% | 13,745 / 99,352 | 13.83%

Among the 12,419 complete questions, 145 have a SAME window and 6,265 have PARTIAL matches only. Another 32 have uncertain evidence without a retained pair. A window can cover only part of a passage. The figures describe overlap with published training text, regardless of the training label.

## Window pairs including incomplete questions

Bison | SAME | PARTIAL | DIFFERENT | UNCERTAIN
---|---:|---:|---:|---:
SAME | 191 | 418 | 1 | 2
PARTIAL | 2 | 22272 | 835 | 62

## Effect of counting multiple distractors

The table averages uniformly over every subset of the indicated size within each question. It uses the observed number of retained distractors per question and requires no independence assumption.

Distractors per question | Expected share with a match
---:|---:
1 | 13.83%
2 | 23.60%
3 | 30.95%
4 | 36.74%
5 | 41.45%
6 | 45.38%
7 | 48.72%
8 | 51.61%

[Window pairs and evidence](pairs.csv) · [Query counts](queries.csv) · [Summary](summary.csv) · [Sensitivity](sensitivity.csv)

## Side-by-side passages

Each page lists the evaluation and training window IDs and the first matching training source. [All training source locations](sources.csv) are keyed by training window ID. Shared pairs appear under each applicable question.

- bg · complete · [1](bg-complete-1.md) [2](bg-complete-2.md) [3](bg-complete-3.md) [4](bg-complete-4.md) [5](bg-complete-5.md) [6](bg-complete-6.md) [7](bg-complete-7.md) [8](bg-complete-8.md) [9](bg-complete-9.md) [10](bg-complete-10.md) [11](bg-complete-11.md) [12](bg-complete-12.md) [13](bg-complete-13.md) [14](bg-complete-14.md) [15](bg-complete-15.md) [16](bg-complete-16.md) [17](bg-complete-17.md) [18](bg-complete-18.md) [19](bg-complete-19.md) [20](bg-complete-20.md) [21](bg-complete-21.md) [22](bg-complete-22.md)
- bn · complete · [1](bn-complete-1.md) [2](bn-complete-2.md) [3](bn-complete-3.md) [4](bn-complete-4.md) [5](bn-complete-5.md) [6](bn-complete-6.md) [7](bn-complete-7.md) [8](bn-complete-8.md) [9](bn-complete-9.md) [10](bn-complete-10.md) [11](bn-complete-11.md) [12](bn-complete-12.md) [13](bn-complete-13.md) [14](bn-complete-14.md) [15](bn-complete-15.md) [16](bn-complete-16.md) [17](bn-complete-17.md) [18](bn-complete-18.md) [19](bn-complete-19.md) [20](bn-complete-20.md) [21](bn-complete-21.md) [22](bn-complete-22.md) [23](bn-complete-23.md) [24](bn-complete-24.md) [25](bn-complete-25.md) [26](bn-complete-26.md) [27](bn-complete-27.md)
- cs · complete · [1](cs-complete-1.md) [2](cs-complete-2.md) [3](cs-complete-3.md) [4](cs-complete-4.md) [5](cs-complete-5.md) [6](cs-complete-6.md) [7](cs-complete-7.md) [8](cs-complete-8.md) [9](cs-complete-9.md) [10](cs-complete-10.md) [11](cs-complete-11.md) [12](cs-complete-12.md) [13](cs-complete-13.md) [14](cs-complete-14.md) [15](cs-complete-15.md) [16](cs-complete-16.md) [17](cs-complete-17.md) [18](cs-complete-18.md) [19](cs-complete-19.md)
- da · complete · [1](da-complete-1.md) [2](da-complete-2.md) [3](da-complete-3.md) [4](da-complete-4.md) [5](da-complete-5.md) [6](da-complete-6.md) [7](da-complete-7.md) [8](da-complete-8.md) [9](da-complete-9.md) [10](da-complete-10.md) [11](da-complete-11.md) [12](da-complete-12.md) [13](da-complete-13.md) [14](da-complete-14.md) [15](da-complete-15.md) [16](da-complete-16.md) [17](da-complete-17.md) [18](da-complete-18.md) [19](da-complete-19.md)
- de · complete · [1](de-complete-1.md) [2](de-complete-2.md) [3](de-complete-3.md) [4](de-complete-4.md) [5](de-complete-5.md) [6](de-complete-6.md) [7](de-complete-7.md) [8](de-complete-8.md) [9](de-complete-9.md) [10](de-complete-10.md) [11](de-complete-11.md) [12](de-complete-12.md)
- en · complete · [1](en-complete-1.md) [2](en-complete-2.md) [3](en-complete-3.md) [4](en-complete-4.md) [5](en-complete-5.md) [6](en-complete-6.md) [7](en-complete-7.md) [8](en-complete-8.md) [9](en-complete-9.md) [10](en-complete-10.md) [11](en-complete-11.md) [12](en-complete-12.md) [13](en-complete-13.md) [14](en-complete-14.md) [15](en-complete-15.md) [16](en-complete-16.md)
- fa · complete · [1](fa-complete-1.md) [2](fa-complete-2.md) [3](fa-complete-3.md) [4](fa-complete-4.md) [5](fa-complete-5.md) [6](fa-complete-6.md) [7](fa-complete-7.md) [8](fa-complete-8.md) [9](fa-complete-9.md) [10](fa-complete-10.md) [11](fa-complete-11.md) [12](fa-complete-12.md) [13](fa-complete-13.md) [14](fa-complete-14.md) [15](fa-complete-15.md) [16](fa-complete-16.md) [17](fa-complete-17.md) [18](fa-complete-18.md) [19](fa-complete-19.md) [20](fa-complete-20.md) [21](fa-complete-21.md) [22](fa-complete-22.md) [23](fa-complete-23.md)
- fi · complete · [1](fi-complete-1.md) [2](fi-complete-2.md) [3](fi-complete-3.md) [4](fi-complete-4.md) [5](fi-complete-5.md) [6](fi-complete-6.md) [7](fi-complete-7.md) [8](fi-complete-8.md) [9](fi-complete-9.md) [10](fi-complete-10.md) [11](fi-complete-11.md) [12](fi-complete-12.md) [13](fi-complete-13.md) [14](fi-complete-14.md) [15](fi-complete-15.md) [16](fi-complete-16.md) [17](fi-complete-17.md) [18](fi-complete-18.md) [19](fi-complete-19.md)
- hi · incomplete · [1](hi-incomplete-1.md)
- hi · complete · [1](hi-complete-1.md) [2](hi-complete-2.md) [3](hi-complete-3.md) [4](hi-complete-4.md) [5](hi-complete-5.md) [6](hi-complete-6.md)
- sr · incomplete · [1](sr-incomplete-1.md)
