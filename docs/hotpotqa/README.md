# English HotpotQA passage overlap and reranking scores

[Audit overview](../../README.md) · [Per-query scores](scores.csv) · [Passage matches](matches.csv)

## Semantic passage overlap

The [eight-task review](../passage_review/README.md) examined 89,085 English HotpotQA passage pairs. **865 of 1,000 questions** had a relevant passage with reviewed factual overlap. **All 1,000** had a match among the unjudged UIBK candidates. Those candidates have no recorded relevance judgment, so we count them separately from labeled negatives.

The Polish review covered relevant passages only and found matches for **879 of 1,000 questions**. The different candidate pools limit comparisons between languages.

The scores below use the original question and normalized body matches. The later semantic review did not change the exclusion set.

## Passage overlap in English HotpotQA

We compared complete passages marked relevant in the [MTEB HotpotQAHardNegatives test set](https://huggingface.co/datasets/mteb/HotpotQA_test_top_250_only_w_correct-v2) with all published Chopper training passages, regardless of the associated training question. Every match below required removing a short first line from the training passage, typically the article title.

| Comparison of passage bodies | Questions with at least one match | Questions with two distinct matching texts |
|---|---:|---:|
| Verbatim | 581 (58.1%) | 197 (19.7%) |
| After Unicode normalization, case folding and whitespace cleanup | 604 (60.4%) | 216 (21.6%) |
| Matching word sequences, ignoring punctuation | 620 (62.0%) | 225 (22.5%) |

Each row includes the stricter matches above it. At the normalized threshold, 388 questions had one matching passage and 216 had two. Excluding every question with at least one such match would leave **396 of 1,000 questions**. Of the 47 questions flagged in the [question review](../mteb_review/shortlist.csv), 45 also had a normalized passage match. Combining both checks gives **606 distinct questions (60.6%)**.

These counts cover relevant passages only. To reproduce the table, run [scripts/compare_passage_bodies.py](../../scripts/compare_passage_bodies.py) on the positive inventory and count distinct `evaluation_text` values per `qid` in `body_matches.csv` for `HotpotQAHardNegatives`.

Earlier work examined [memorization on HotpotQA](https://aclanthology.org/2025.findings-emnlp.993/) and [5-gram overlap between training and evaluation contexts](https://aclanthology.org/2026.findings-acl.696.pdf#page=21). A separate comparison with the official HotpotQA training split would show how much of the overlap already exists in the source dataset.

## UIBK top 100 candidates

The [released rankings](https://github.com/wiiiktor/chopper_demo/blob/0f7880fd82efdb219fff69ae5fb2d3008be16e71/examples/hotpotqa_hn/uibk-embedding-v1_top100.json.gz) contain 100 candidates per question and 82,044 distinct corpus IDs. For **995 of 1,000 questions**, at least one candidate without a positive relevance label matched training verbatim after allowing title removal. Normalization raised that to **997 of 1,000**. These are counts of questions, not percentages of candidate texts. One candidate (32973396) has only a title, Cameron Bradfield.

The positive references and retrieved candidates form separate sets. The scoring comparison below uses the original 604 relevant-passage matches and 47 question matches. It does not exclude unjudged candidates. The [training data filters](../datasets.md) include matches from both sets. Polish HotpotQA uses a different first-stage retriever. The English rankings do not establish Polish candidate coverage.

## HotpotQA scores after excluding flagged questions

The [published pipeline](https://github.com/wiiiktor/chopper_demo/tree/0f7880fd82efdb219fff69ae5fb2d3008be16e71/examples/hotpotqa_hn) reports 0.876 NDCG@10. Our rerun scored **0.8718** on all 1,000 questions and **0.8565** on the 394 remaining after both exclusions. Each row averages over the questions in that subset.

| Subset | Questions | UIBK retriever | UIBK + Chopper | Reranking gain |
|---|---:|---:|---:|---:|
| Full benchmark | 1,000 | 0.8099 | 0.8718 | +0.0619 |
| Exclude normalized passage matches | 396 | 0.7813 | 0.8572 | +0.0760 |
| Exclude passage or question matches | 394 | 0.7806 | 0.8565 | +0.0759 |
| Flagged by either check | 606 | 0.8290 | 0.8817 | +0.0528 |

The retriever already scored higher on flagged questions. Chopper added more on the remaining questions. The difference in gains (flagged minus remaining) was −0.0231, with a 95% bootstrap interval of [−0.0470, +0.0011]. The score change after filtering does not establish a causal effect of training overlap.

## Reproduce the scores

Run `python docs/hotpotqa/summary.py` with NumPy to reproduce the [results table](#hotpotqa-scores-after-excluding-flagged-questions) from [scores.csv](scores.csv). Each row contains one query ID, the exclusion flags and the two NDCG@10 scores. The calculation pairs both scores for each question and resamples questions independently within the flagged and remaining groups. The 95% percentile interval uses 10,000 draws with seed 42.

[Passage matches](matches.csv) lists 820 distinct query and corpus ID pairs from the [passage scan](../passages.md). To reconstruct the list, filter the positive inventory's `body_matches.csv` to English HotpotQAHardNegatives rows with positive scores and match type `verbatim` or `normalized`, then deduplicate by qid and cid. Of 604 questions with a matching relevant passage, 569 had one or more such passages among UIBK's top 100. The passage exclusion covers all 604. The union also excludes [reviewed question and shared fact matches](../mteb_review/shortlist.csv). Negative and unjudged passages are outside this calculation.

## Reproduce the rankings

The [upstream example](https://github.com/wiiiktor/chopper_demo/tree/0f7880fd82efdb219fff69ae5fb2d3008be16e71/examples/hotpotqa_hn) ships UIBK rankings. We ran the base Chopper model on those candidates using the default tournament. The published 0.876 and reproduced 0.871793 differ for reasons we have not established. The scorer pins the evaluation dataset revisions and compares positive labels across them. The upstream model loader resolves weights at run time.

From the audit repository root, use a CUDA environment with PyTorch, datasets and the upstream chopper-rag dependencies installed.

```bash
git clone https://github.com/wiiiktor/chopper_demo.git data/chopper_demo_repo
git -C data/chopper_demo_repo checkout 0f7880fd82efdb219fff69ae5fb2d3008be16e71
export PYTHONPATH="$PWD/data/chopper_demo_repo/integrations/chopper-rag:$PYTHONPATH"
USE_TF=0 python -u scripts/rescore_hotpot.py --gpu
```

The scorer writes rankings, flags and per-query scores under `results/hotpot/`. Use `--flags-only` for the exclusion list alone or `--predictions results/hotpot/chopper.json` to rescore a saved run without model inference.
