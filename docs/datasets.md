# Partially decontaminated Chopper training data

Both datasets are built and verified locally. They use the 15 training splits in the released three-stage Chopper 0.31B recipe. See the [Wikipedia results](retraining.md) for both variants and the controls.

| Hugging Face dataset ID | Training rows | Training passage occurrences |
|---|---:|---:|
| `RockTheBoat/chopper_wikimulti_decontaminated_dropped` | 103,649 | 1,524,898 |
| `RockTheBoat/chopper_wikimulti_decontaminated_pruned` | 180,575 | 2,585,430 |

Both variants use the same frozen list of training rows and passage indices from the [published Chopper data](https://huggingface.co/datasets/wiiiktor/chopper_demo/tree/e9955f283acb389c6f7774621c1c60cca3aa27c2). These frozen filters include the WikipediaRerankingMultilingual semantic review. The [eight additional passage reviews](passage_review/README.md) were completed after publication and are outside these filters. The filters also include reviewed question and answer-fact matches from all ten tasks, exact and normalized passage checks including punctuation-insensitive word matches, Wikipedia lexical overlap, and English HotpotQA candidates from the released UIBK top 100.

| Training stage | Original | Dropped | Pruned |
|---|---:|---:|---:|
| Benchmark and Wikipedia chains | 54,000 | 17,663 | 42,338 |
| Rerank set | 54,923 | 34,896 | 51,385 |
| Final mix | 102,654 | 51,090 | 86,852 |
| **Total** | 211,577 | 103,649 | 180,575 |

**Dropped** excludes every row touched by any selected match. **Pruned** also drops rows with a question or answer-fact match, required support, a marked KEEP span, ambiguous supervision or no remaining passages. Otherwise it removes the flagged negatives, preserves passage order and remaps KEEP indices. It keeps **76,926 additional rows** by removing **175,161 passages** from those rows.

The names describe the main evaluation target. Filtering is partial. Retrieval and AI review can miss genuine overlap or flag unrelated material. The review counts overlapping factual claims in passage windows, including translations and paraphrases, with a threshold of 20% relative to the window with more claims. The current filters do not cover every benchmark's distractors or establish absence of other overlap.

## What the filters cover

- [Questions and answer facts](questions.md) across ten tasks. The 487 retained pairs map through normalized training question groups to 601 linked training rows. For example, the [RuBQ review](rubq/README.md) identified 199 pairs across 139 questions. Both variants remove all 284 linked training rows.
- [Wikipedia passages](wikipedia/passages/README.md) in both roles, across both Bison selection tiers. Remove all training occurrences of windows judged SAME or PARTIAL. The lexical filter also marks the training passages contributing to at least 50% aggregate coverage of distinct eight-word sequences in an evaluation passage, using all three training stages. This covers 385 evaluation passages. The replication using stages 1 and 3 alone counted 383.
- [Passage body checks](passages.md) on the relevant references for all ten tasks. Include full, normalized and word-token matches with optional first-line removal. For [English HotpotQA](hotpotqa/README.md), include the actual UIBK top 100 as well. Unjudged candidates can trigger removal even when neither training nor evaluation labels the passage relevant.

The frozen filters exclude raw embedding scores and unreviewed Bison flags. The later semantic scan skipped T2Reranking and covered only relevant passages for Polish HotpotQA because the first-stage candidate list was unavailable.

## Decisions and verification

[Training coordinates](pruning/flags.csv.gz) · [Row decisions](pruning/decisions.csv.gz) · [Counts by split](pruning/stats.json) · [Source hashes](pruning/source.sha256)

The frozen mask covers 107,928 training rows. Both variants drop 31,002 rows. The remaining 76,926 affected rows are dropped in the first version and shortened in the second.

| First applicable reason for dropping a row in both versions | Rows |
|---|---:|
| Reviewed question or answer-fact match | 601 |
| Ambiguous answerability | 1 |
| No remaining passages | 56 |
| Removed passage contains a KEEP span | 27,978 |
| Removed passage provides annotated support | 2,366 |

The ambiguous TriviaQA row has a non-finite `allin` value. A removable passage must have group −1, no membership in the source support groups and no KEEP span. This rule protects annotated evidence. It cannot guarantee that an unannotated negative supplies no useful context.

In the coordinate file, lines are one-based and passage indices are zero-based. Passage −1 marks a whole question group occurrence. In the decision file, `edit` means removal of the listed passages only in the pruned variant. All other actions remove the row in both variants. Rows absent from this file are unchanged. For a surviving passage, subtract the number of smaller removed indices to recover its new index.

We verified source checksums, context and label keys, byte offsets for retained Wikipedia matches, passage order, remapped spans and unchanged validation files. No byte-identical copy of a passage flagged in the frozen mask remained in either training set. Token-level truncation may change which passages the model sees after pruning.

## Rebuild from the frozen mask

Use Python 3.11 with PyArrow and huggingface-hub. The dataset files are paired JSONL for the original trainer. The unmodified validation inputs are `val` and `hs`. The Polish fourth stage and auxiliary retrieval pools are excluded.

```bash
python scripts/fetch_pruning_inputs.py
python scripts/build_pruned.py
python scripts/package_pruned.py
python scripts/publish_pruned.py
```

The last command checks the local package hashes. Publishing is a separate operation. Recomputing the mask itself requires the original local audit exports and cached HotpotQA Arrow files used by [pruning_evidence.py](../scripts/pruning_evidence.py). The [independent verification script](../scripts/verify_pruned.py) also requires the full local review snapshot, question-source map and orjson.

[Wikipedia retraining results](retraining.md) · [Audit overview](../README.md)
