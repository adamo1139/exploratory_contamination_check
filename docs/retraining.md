# Does removing detected overlap change Wikipedia reranking scores?

We evaluated the author's released Chopper checkpoint and five independent retrainings on the same 24,000 WikipediaRerankingMultilingual questions. **Removing detected overlap did not lower MAP@1000 relative to our full-data run.** The pruned model scored 0.001967 higher than that run and 0.002340 lower than the size-matched random control.

## Wikipedia results

Each checkpoint link opens its Hugging Face model page. All scores come from our local evaluation on December 17, 2026.

| Checkpoint | All 24,000 | Flagged 18,253 | Unflagged 5,747 |
|---|---:|---:|---:|
| [Author’s release](https://huggingface.co/wiiiktor/chopper-0.31B/tree/9b26726d3bc14d8382672b9e936f65747a36a7eb) | 0.964663 | 0.964836 | 0.964114 |
| [Original data](https://huggingface.co/RockTheBoat/chopper-0.31B-original) | 0.956616 | 0.957049 | 0.955241 |
| [Pruned](https://huggingface.co/RockTheBoat/chopper-0.31B-pruned) | 0.958583 | 0.959483 | 0.955722 |
| [Random](https://huggingface.co/RockTheBoat/chopper-0.31B-random) | 0.960923 | 0.961078 | 0.960430 |
| [Dropped](https://huggingface.co/RockTheBoat/chopper-0.31B-dropped) | 0.958902 | 0.958865 | 0.959019 |
| [Keep flagged](https://huggingface.co/RockTheBoat/chopper-0.31B-keep-flagged-matched) | 0.957246 | 0.957454 | 0.956585 |

[Download the scores as CSV](wikipedia/retraining.csv) · [Review the overlap evidence](wikipedia/README.md)

We used the same groups for every model. A question was flagged if our semantic review found a question, answer fact, relevant passage or distractor match in the **original** training set. Of 18,253 flagged questions, 18,252 had a passage match. The question review added one more. Unflagged questions may contain missed matches. The separate lexical checks contributed to training filters but did not define these evaluation groups.

## What the controls tell us

The three size-matched runs had the same number of rows, passages and optimizer updates in each stage. The model that kept every flagged training row scored **0.001337 below** the pruned model overall. It scored 0.002029 lower on flagged questions and 0.000863 higher on unflagged questions. The random control scored highest among the five retrainings on both groups.

The author's checkpoint scored **0.008047 above** our full-data reproduction. That gap exceeds the entire 0.004307 spread among our retrainings. We therefore use our own full-data run as the baseline for filtering comparisons. The release gap remains unexplained.

These runs show no consistent advantage from retaining detected overlap. Each training condition used one seed. The controls differ in source mix, token exposure and potentially difficulty. The aggregate scores alone cannot establish statistical significance or isolate how much overlap affected the released model. These results cover Wikipedia only.

## Training conditions

| Run | Training rows | Passage occurrences | Optimizer updates |
|---|---:|---:|---:|
| Original data | 211,577 | 3,225,941 | 52,895 |
| Pruned | 180,575 | 2,585,430 | 45,145 |
| Random | 180,575 | 2,585,430 | 45,145 |
| Dropped | 103,649 | 1,524,898 | 25,913 |
| Keep flagged | 180,575 | 2,585,430 | 45,145 |

- **Pruned** removed 31,002 rows and trimmed 175,161 negative passages from 76,926 others. **Dropped** removed all 107,928 affected rows. Both used the [frozen evidence from ten tasks](datasets.md). At training time, only Wikipedia had a completed semantic passage review. The [eight later reviews](passage_review/README.md) did not affect these runs.
- **Random** redistributed the pruning actions within groups matched by split, dataset, answerability, passage count and removable negatives (sampling seed 20261217). It could remove flagged content by chance.
- **Keep flagged** preserved all 107,928 affected rows intact. It sampled 72,647 unflagged rows and removed 185,428 negatives from those rows to match stage totals (sampling seed 20261218).

Each retraining started from the same [mmBERT-base weights](https://huggingface.co/jhu-clsp/mmBERT-base/tree/c5955035435e2bf121cde7f3c8863ef52ff35d82) and used seed 0. We trained one epoch per stage with a fresh AdamW optimizer, carrying each model's weights forward. We used one GPU per run, packed sequences, a microbatch of four and one optimizer update per batch. The [upstream recipe](https://github.com/wiiiktor/chopper_demo/blob/0f7880fd82efdb219fff69ae5fb2d3008be16e71/chains/full_recipe.sh) accumulates four single examples. The effective batch size is four in both setups.

## Reproduce the evaluation

The [evaluator](https://github.com/adamo1139/chopper_demo_reproduction/blob/99a88b92e7c070a4908f96e971425ca0f220b0a9/chains/eval_wiki.py) reads the [test files](https://huggingface.co/datasets/mteb/WikipediaRerankingMultilingual/tree/803771c366038ed587b21e3d8fe25f8f73134fad) in the supplied candidate order. Chopper compares nine passages per question using 900-character windows for long passages. Ties use descending document ID. With one relevant passage, average precision equals the reciprocal of its rank. Each language contributes 1,500 questions, so the overall mean weights all 16 languages equally. Subgroup means pool questions across languages.

From the [training fork](https://github.com/adamo1139/chopper_demo_reproduction/tree/99a88b92e7c070a4908f96e971425ca0f220b0a9), follow the [environment and training instructions](https://github.com/adamo1139/chopper_demo_reproduction/blob/99a88b92e7c070a4908f96e971425ca0f220b0a9/chains/DDP.md). With the test files under `$CHOPPER_DATA`, run

```bash
bash chains/eval_wiki.sh --data "$CHOPPER_DATA/WikipediaRerankingMultilingual" --gpus 0
```

The evaluator pins the author's release and resolves the RockTheBoat models at runtime. It saves the selected revisions, per-query predictions and summaries under `ddp_runs/wiki/`. This report contains the six aggregate log entries rounded to six decimals. It does not include per-query predictions or confidence intervals.
