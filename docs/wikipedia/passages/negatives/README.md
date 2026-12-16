# Wikipedia distractor passage review · high-confidence selection

[Combined results for both confidence tiers](../README.md)

Snapshot `1f7bda6cda98b1ef-1202605` covers 1,202,605 of 1,202,605 Bison decisions. Rates cover 24,000 questions with all eight distractors screened. Each passage is counted once per question, even when multiple training windows match it.

Qwen3-Embedding-8B retrieved five training windows per evaluation window. The raw screen includes Bison SAME and PARTIAL. The selected set includes all SAME and only PARTIAL with confidence of at least 0.80. AI reviewers estimated the fraction of specific facts shared relative to the window with more claims. SAME starts at 90% and PARTIAL at 20%. Both count toward retained matches. DIFFERENT and UNCERTAIN are excluded. The estimates are qualitative and each new pair received one review.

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
hi | 1,500 | 1,275 | 812 | 780 | 52.00% | 1,650 / 12,000 | 13.75%
it | 1,500 | 1,224 | 806 | 773 | 51.53% | 1,555 / 12,000 | 12.96%
nl | 1,500 | 1,176 | 776 | 757 | 50.47% | 1,585 / 12,000 | 13.21%
no | 1,500 | 1,189 | 797 | 771 | 51.40% | 1,716 / 12,000 | 14.30%
pt | 1,500 | 1,213 | 832 | 805 | 53.67% | 1,782 / 12,000 | 14.85%
ro | 1,500 | 1,241 | 862 | 838 | 55.87% | 1,842 / 12,000 | 15.35%
sr | 1,500 | 1,259 | 888 | 855 | 57.00% | 1,895 / 12,000 | 15.79%
sv | 1,500 | 1,176 | 836 | 799 | 53.27% | 1,821 / 12,000 | 15.17%
TOTAL | 24,000 | 19,486 | 13,032 | 12,570 | 52.38% | 27,154 / 192,000 | 14.14%

Among the 24,000 complete questions, 278 have a SAME window and 12,292 have PARTIAL matches only. Another 51 have uncertain evidence without a retained pair. A window can cover only part of a passage. The figures describe overlap with published training text, regardless of the training label.

## Window pairs including incomplete questions

Bison | SAME | PARTIAL | DIFFERENT | UNCERTAIN
---|---:|---:|---:|---:
SAME | 340 | 785 | 1 | 4
PARTIAL | 13 | 43906 | 1701 | 88

## Effect of counting multiple distractors

The table averages uniformly over every subset of the indicated size within each question. It uses the observed number of retained distractors per question and requires no independence assumption.

Distractors per question | Expected share with a match
---:|---:
1 | 14.14%
2 | 24.11%
3 | 31.59%
4 | 37.45%
5 | 42.20%
6 | 46.15%
7 | 49.50%
8 | 52.38%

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
- hi · complete · [1](hi-complete-1.md) [2](hi-complete-2.md) [3](hi-complete-3.md) [4](hi-complete-4.md) [5](hi-complete-5.md) [6](hi-complete-6.md) [7](hi-complete-7.md) [8](hi-complete-8.md) [9](hi-complete-9.md) [10](hi-complete-10.md) [11](hi-complete-11.md) [12](hi-complete-12.md) [13](hi-complete-13.md) [14](hi-complete-14.md) [15](hi-complete-15.md) [16](hi-complete-16.md) [17](hi-complete-17.md) [18](hi-complete-18.md) [19](hi-complete-19.md) [20](hi-complete-20.md) [21](hi-complete-21.md)
- it · complete · [1](it-complete-1.md) [2](it-complete-2.md) [3](it-complete-3.md) [4](it-complete-4.md) [5](it-complete-5.md) [6](it-complete-6.md) [7](it-complete-7.md) [8](it-complete-8.md) [9](it-complete-9.md) [10](it-complete-10.md) [11](it-complete-11.md) [12](it-complete-12.md) [13](it-complete-13.md) [14](it-complete-14.md) [15](it-complete-15.md) [16](it-complete-16.md) [17](it-complete-17.md) [18](it-complete-18.md)
- nl · complete · [1](nl-complete-1.md) [2](nl-complete-2.md) [3](nl-complete-3.md) [4](nl-complete-4.md) [5](nl-complete-5.md) [6](nl-complete-6.md) [7](nl-complete-7.md) [8](nl-complete-8.md) [9](nl-complete-9.md) [10](nl-complete-10.md) [11](nl-complete-11.md) [12](nl-complete-12.md) [13](nl-complete-13.md) [14](nl-complete-14.md) [15](nl-complete-15.md) [16](nl-complete-16.md) [17](nl-complete-17.md) [18](nl-complete-18.md)
- no · complete · [1](no-complete-1.md) [2](no-complete-2.md) [3](no-complete-3.md) [4](no-complete-4.md) [5](no-complete-5.md) [6](no-complete-6.md) [7](no-complete-7.md) [8](no-complete-8.md) [9](no-complete-9.md) [10](no-complete-10.md) [11](no-complete-11.md) [12](no-complete-12.md) [13](no-complete-13.md) [14](no-complete-14.md) [15](no-complete-15.md) [16](no-complete-16.md) [17](no-complete-17.md) [18](no-complete-18.md) [19](no-complete-19.md) [20](no-complete-20.md)
- pt · complete · [1](pt-complete-1.md) [2](pt-complete-2.md) [3](pt-complete-3.md) [4](pt-complete-4.md) [5](pt-complete-5.md) [6](pt-complete-6.md) [7](pt-complete-7.md) [8](pt-complete-8.md) [9](pt-complete-9.md) [10](pt-complete-10.md) [11](pt-complete-11.md) [12](pt-complete-12.md) [13](pt-complete-13.md) [14](pt-complete-14.md) [15](pt-complete-15.md) [16](pt-complete-16.md) [17](pt-complete-17.md) [18](pt-complete-18.md) [19](pt-complete-19.md) [20](pt-complete-20.md)
- ro · complete · [1](ro-complete-1.md) [2](ro-complete-2.md) [3](ro-complete-3.md) [4](ro-complete-4.md) [5](ro-complete-5.md) [6](ro-complete-6.md) [7](ro-complete-7.md) [8](ro-complete-8.md) [9](ro-complete-9.md) [10](ro-complete-10.md) [11](ro-complete-11.md) [12](ro-complete-12.md) [13](ro-complete-13.md) [14](ro-complete-14.md) [15](ro-complete-15.md) [16](ro-complete-16.md) [17](ro-complete-17.md) [18](ro-complete-18.md) [19](ro-complete-19.md) [20](ro-complete-20.md) [21](ro-complete-21.md)
- sr · complete · [1](sr-complete-1.md) [2](sr-complete-2.md) [3](sr-complete-3.md) [4](sr-complete-4.md) [5](sr-complete-5.md) [6](sr-complete-6.md) [7](sr-complete-7.md) [8](sr-complete-8.md) [9](sr-complete-9.md) [10](sr-complete-10.md) [11](sr-complete-11.md) [12](sr-complete-12.md) [13](sr-complete-13.md) [14](sr-complete-14.md) [15](sr-complete-15.md) [16](sr-complete-16.md) [17](sr-complete-17.md) [18](sr-complete-18.md) [19](sr-complete-19.md) [20](sr-complete-20.md) [21](sr-complete-21.md) [22](sr-complete-22.md) [23](sr-complete-23.md) [24](sr-complete-24.md)
- sv · complete · [1](sv-complete-1.md) [2](sv-complete-2.md) [3](sv-complete-3.md) [4](sv-complete-4.md) [5](sv-complete-5.md) [6](sv-complete-6.md) [7](sv-complete-7.md) [8](sv-complete-8.md) [9](sv-complete-9.md) [10](sv-complete-10.md) [11](sv-complete-11.md) [12](sv-complete-12.md) [13](sv-complete-13.md) [14](sv-complete-14.md) [15](sv-complete-15.md) [16](sv-complete-16.md) [17](sv-complete-17.md) [18](sv-complete-18.md) [19](sv-complete-19.md) [20](sv-complete-20.md) [21](sv-complete-21.md)
