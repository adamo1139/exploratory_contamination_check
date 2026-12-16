# Wikipedia relevant passage review · high-confidence selection

[Combined results for both confidence tiers](../README.md)

Snapshot `1f7bda6cda98b1ef-1202605` includes all 24,000 relevant passages. Questions are counted once per language and ID, even if several training windows match.

Qwen3-Embedding-8B retrieved five training windows per evaluation window. Raw flags include all Bison SAME and PARTIAL pairs. Review covered all SAME pairs and PARTIAL pairs with confidence of at least 0.80. AI reviewers estimated the fraction of shared claims relative to the window with more claims. SAME starts at 90% and PARTIAL at 20%. The counts exclude uncertain and rejected pairs. Each new pair received one review. A window may cover only part of the passage.

Language | Questions | Raw flags | Selected | SAME | PARTIAL only | Retained | Rate
---|---:|---:|---:|---:|---:|---:|---:
bg | 1,500 | 487 | 201 | 1 | 185 | 186 | 12.40%
bn | 1,500 | 577 | 264 | 5 | 249 | 254 | 16.93%
cs | 1,500 | 446 | 186 | 0 | 172 | 172 | 11.47%
da | 1,500 | 461 | 192 | 1 | 186 | 187 | 12.47%
de | 1,500 | 409 | 154 | 0 | 135 | 135 | 9.00%
en | 1,500 | 450 | 187 | 3 | 173 | 176 | 11.73%
fa | 1,500 | 542 | 235 | 0 | 221 | 221 | 14.73%
fi | 1,500 | 459 | 204 | 0 | 195 | 195 | 13.00%
hi | 1,500 | 547 | 215 | 2 | 201 | 203 | 13.53%
it | 1,500 | 443 | 171 | 0 | 152 | 152 | 10.13%
nl | 1,500 | 443 | 198 | 1 | 182 | 183 | 12.20%
no | 1,500 | 493 | 233 | 3 | 222 | 225 | 15.00%
pt | 1,500 | 500 | 208 | 1 | 190 | 191 | 12.73%
ro | 1,500 | 513 | 219 | 2 | 209 | 211 | 14.07%
sr | 1,500 | 522 | 261 | 4 | 241 | 245 | 16.33%
sv | 1,500 | 480 | 198 | 1 | 183 | 184 | 12.27%
TOTAL | 24,000 | 7,772 | 3,326 | 24 | 3,096 | 3,120 | 13.00%

## Window pair decisions

Scope | SAME | PARTIAL | DIFFERENT | UNCERTAIN
---|---:|---:|---:|---:
All relevant pairs | 26 | 5,090 | 262 | 76

## Questions with all eight distractors screened

All 24,000 questions have complete coverage for both roles. Of these, 454 have relevant matches only, 9,904 have distractor matches only, 2,666 have both and 10,976 have neither. The combined rate is 54.27% for this subset.

[New relevant pairs from the earlier 269,500-decision snapshot](new.csv) · [All relevant pairs](pairs.csv) · [Queries](queries.csv) · [Summary](summary.csv) · [Distractor review](../negatives/README.md)

## Side-by-side passages

Each page lists the evaluation and training window IDs and the first matching training source. [All training source locations](sources.csv) are keyed by training window ID. Shared pairs appear under each applicable question.

- bg · complete · [1](bg-complete-1.md) [2](bg-complete-2.md) [3](bg-complete-3.md)
- bn · complete · [1](bn-complete-1.md) [2](bn-complete-2.md) [3](bn-complete-3.md) [4](bn-complete-4.md)
- cs · complete · [1](cs-complete-1.md) [2](cs-complete-2.md) [3](cs-complete-3.md)
- da · complete · [1](da-complete-1.md) [2](da-complete-2.md) [3](da-complete-3.md)
- de · complete · [1](de-complete-1.md) [2](de-complete-2.md)
- en · complete · [1](en-complete-1.md) [2](en-complete-2.md)
- fa · complete · [1](fa-complete-1.md) [2](fa-complete-2.md) [3](fa-complete-3.md)
- fi · complete · [1](fi-complete-1.md) [2](fi-complete-2.md) [3](fi-complete-3.md)
- hi · complete · [1](hi-complete-1.md) [2](hi-complete-2.md) [3](hi-complete-3.md)
- it · complete · [1](it-complete-1.md) [2](it-complete-2.md)
- nl · complete · [1](nl-complete-1.md) [2](nl-complete-2.md) [3](nl-complete-3.md)
- no · complete · [1](no-complete-1.md) [2](no-complete-2.md) [3](no-complete-3.md)
- pt · complete · [1](pt-complete-1.md) [2](pt-complete-2.md) [3](pt-complete-3.md)
- ro · complete · [1](ro-complete-1.md) [2](ro-complete-2.md) [3](ro-complete-3.md)
- sr · complete · [1](sr-complete-1.md) [2](sr-complete-2.md) [3](sr-complete-3.md)
- sv · complete · [1](sv-complete-1.md) [2](sv-complete-2.md)
