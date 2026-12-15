# HotpotQAHardNegatives scoring

Run `python docs/hotpotqa/summary.py` with NumPy to reproduce the [results table](../../README.md#hotpotqa-scores-after-excluding-flagged-questions) from [scores.csv](scores.csv). Each row contains one query ID, the exclusion flags and the two NDCG@10 scores. The calculation pairs both scores for each question and resamples questions independently within the flagged and remaining groups. The 95% percentile interval uses 10,000 draws with seed 42.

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
