# Chopper audit guide

[Headline results](../README.md) · [Question review across ten tasks](questions.md) · [Wikipedia questions and passages](wikipedia/README.md) · [Passage review across eight tasks](passage_review/README.md) · [English HotpotQA](hotpotqa/README.md) · [Training datasets](datasets.md) · [Wikipedia retraining results](retraining.md)

## Original Wikipedia pilot

[How to reproduce the runs](reproduce.md) · [Examples](../README.md) · [Side-by-side report](../matches.md) · [Question-only LLM Decontaminator](decontaminator.md) · [Nine additional MTEB boards](mteb.md) · [Wikipedia judge review](wikipedia/README.md)

This section records the December 14, 2026 comparison of [Chopper 0.31B](https://huggingface.co/wiiiktor/chopper-0.31B) fine-tuning data with [WikipediaRerankingMultilingual](https://huggingface.co/datasets/mteb/WikipediaRerankingMultilingual). The audit searched the published texts and labels. It did not run Chopper, score a reranker, or examine pretraining data.

## Data used

The [training recipe](https://github.com/wiiiktor/chopper_demo/blob/1926ace00d4e20b04994b1ac3acf933948e4ef2c/chains/full_recipe.sh) identifies three stages for the base model. Each split has a context file (`ctx_*`) and a label file (`qw_*`). The label spans mark the passage text the model was trained to keep.

| Stage | Directory | Splits | Training rows |
|---|---|---:|---:|
| 1 | `benchmark_chains` | 3 | 27,000 |
| 1 | `wikipedia_chains` | 1 | 27,000 |
| 2 | `rerank_set` | 1 | 54,923 |
| 3 | `final_mix/train` | 10 | 102,654 |
| Total | | 15 | 211,577 |

The test set contains 1,500 questions in each of 16 languages. Each question has one relevant passage and eight distractors, giving 24,000 questions and 216,000 passage records. Query IDs repeat across languages. Use **language and query ID** together.

The original download used evaluation revision `cb72dd64b82e14992407bd559d23cc178f1f1327`. All 64 test Parquet files had identical Git blob IDs at the MTEB revision pinned in the [guide](reproduce.md). We checked the downloaded files against repository hashes and compared context and label keys within each split.

## From text to candidates

1. **Lexical scan.** [experiments/audit.py](../experiments/audit.py) lowercased questions and joined Unicode word tokens with spaces. It found 136,977 unique training questions and zero exact evaluation question matches. [experiments/lexical.py](../experiments/lexical.py) reproduced the [author’s scope](https://github.com/wiiiktor/chopper_demo/blob/1926ace00d4e20b04994b1ac3acf933948e4ef2c/scripts/rr/mteb_submission/leak_check.py) using stages 1 and 3, then included stage 2. A hit requires a contiguous word 8-gram. For passages of four to seven words the whole passage must match. Three shorter distractors were skipped.
2. **Question retrieval.** [experiments/semantic.py](../experiments/semantic.py) independently embedded both sets of questions with multilingual E5-small and BGE-M3. Exact inner-product search over normalized vectors retained 20 neighbors per test question. The encoders agreed on the first neighbor for 2,913 questions. BGE’s first neighbor appeared in E5’s top 20 for 8,939 questions. A separate [sample](../experiments/sample.py) of 100 BGE first neighbors yielded zero direct equivalents on review.
3. **Evidence extraction.** [experiments/evidence.py](../experiments/evidence.py) joined contexts and labels by split, dataset and row. It merged overlapping or adjoining spans and concatenated selected text in passage order. Two empty QASPER spans were discarded. The 316,819 passage references yielded 205,331 distinct KEEP excerpts after whitespace normalization.
4. **Evidence retrieval.** [experiments/passage_search.py](../experiments/passage_search.py) embedded the excerpts and test passages with BGE-M3 and retained the five closest excerpts per passage. Mean nearest cosine was 0.583671 for relevant passages and 0.584921 for distractors.
5. **Joint matching.** [experiments/exposure.py](../experiments/exposure.py) linked each excerpt back to all training question groups containing it. A match requires a shared training question group between the question search and the passage search. The strict screen used rank one in both searches, without a cosine threshold. The broader screen used 20 questions and five excerpts.

| Check | Relevant passages out of 24,000 | Distractors out of 192,000 |
|---|---:|---:|
| Any lexical hit, stages 1 and 3 | 185 | 1,597 |
| Any lexical hit, all stages | 188 | 1,621 |
| At least half the distinct grams across all training passages | 43 | 342 |
| At least half within one training passage | 41 | 336 |
| Any hit within an individual KEEP span | 29 | 241 |
| BGE joint match, top 1 × 1 | 927 | 2,885 |
| BGE joint match, top 20 × 5 | 9,218 | 32,416 |

Counts refer to distinct test passage records. A passage can have several matching training rows. The judge received only the 927 strict relevant-passage matches and two additional checks.

## Adjudication and translations

[Source preparation](../experiments/judge.py) selected the first linked source row when several rows supplied the same question group and excerpt. This happened for 244 of 929 pairs. The [OpenRouter judge](../scripts/judge_openrouter.py) used `openai/gpt-6-luna`, low reasoning, 15 concurrent requests and structured JSON. It received the two questions, the evaluation passage, the training answer and the KEEP excerpt. Scores, ranks and check status were withheld.

| Luna label | Strict pairs | Different question languages |
|---|---:|---:|
| Direct | 14 | 13 |
| Intermediate | 6 | 6 |
| Evidence only | 46 | 39 |
| Topic only | 761 | 690 |
| Unrelated | 87 | 79 |
| Uncertain | 13 | 13 |
| Total | 927 | 840 |

The [report](../matches.md) includes all 66 strict pairs from the first three labels, including disputed decisions, plus two separately selected checks. The [Italian](../matches.md#pair-67) and [Dutch](../matches.md#pair-68) pairs fell outside the strict screen. The [Norwegian](../matches.md#pair-4) pair was already among the 927. Review notes are separate from Luna’s labels. Two supporting quotes failed the verbatim substring check.

Luna translated the non-English text in 60 pairs. English training questions sometimes had non-English excerpts. The report includes manual corrections to the Spanish lonafarnib text, Portuguese meteorite text and Serbian work titles. The committed Markdown preserves the original and English versions.

## Matched SQuAD comparison

[experiments/control.py](../experiments/control.py) compared 8,088 English Wikipedia single-hop training examples with 8,088 SQuAD v1.1 examples. It matched opening question word category, question length in four-word bins and evidence length in ten-word bins. Each example contributed one question and one excerpt. Exact normalized training questions and excerpts were excluded from the SQuAD pool. Both searches were rerun against the smaller banks.

| Search | Chopper relevant / distractor | SQuAD relevant / distractor | Difference of gaps, percentage points (95% interval) |
|---|---:|---:|---:|
| Top 1 × 1 | 8.37% / 3.02% | 6.51% / 1.87% | +0.71 (+0.28 to +1.15) |
| Top 20 × 5 | 71.86% / 41.76% | 67.26% / 34.05% | −3.10 (−3.84 to −2.37) |

For each query, subtract the mean hit indicator of its eight distractors from the relevant hit indicator. Then subtract the SQuAD gap from the Chopper gap. Intervals use the mean paired difference plus or minus 1.96 standard errors over queries, conditional on the selected banks.

## Runs excluded from the report

- E5-small completed question retrieval and input-length measurement. Its CPU passage encoding was interrupted. There are no E5 passage retrieval or [sensitivity](../experiments/sensitivity.py) results in the report.
- An earlier Qwen3-4B-Instruct-2507 judging pass ran locally. Its verdicts were removed before Luna adjudication.
