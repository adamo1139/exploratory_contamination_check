# Retraining Chopper with and without detected overlap

## Question and comparison

How does removing the training examples and passages identified by this audit change reranking quality on the original ten MTEB tasks? The Wikipedia review is complete and [both filtered datasets](datasets.md) have been built. The planned experiment trains two models and evaluates three checkpoints. The version that drops every affected row is available for a separate sensitivity check.

| Checkpoint | Starting point | Training data | Purpose |
|---|---|---|---|
| Released Chopper 0.31B | Published weights | Author's run | Check the evaluation setup |
| Replication | Pretrained mmBERT-base | All 211,577 labeled rows | Measure reproducibility |
| Pruned | Same pretrained weights | Filtered copy of the same three stages | Measure the effect of this pruning policy |

The primary contrast is **pruned minus replication**. Report replication minus released separately. Never initialize the pruned arm from a fine-tuned checkpoint of the full arm.

## Freeze the audit before training

1. Freeze the [completed Wikipedia review](wikipedia/passages/README.md) covering all 24,000 questions and their 216,000 passages across 16 languages.
2. Freeze the available evidence for **all ten tasks** at a recorded cutoff. Include [question reviews](questions.md#question-results-by-evaluation-set), shared answer facts, exact and normalized passage matches, lexical matches and reviewed semantic matches. Record unfinished checks and missing sources per task. A missing check or an unflagged sample does not establish absence of overlap.
3. Record input revisions, checksums, normalization rules, model and prompt revisions, retrieval depth, review thresholds and decision files. The Wikipedia scan reviewed all Bison SAME pairs plus PARTIAL pairs with probability of at least 0.50 across two tiers. Use final SAME and PARTIAL decisions. Exclude DIFFERENT and UNCERTAIN from removal on that evidence alone. The 90% and 20% boundaries describe estimated shared facts relative to the window with more claims.
4. Freeze per-task evaluation masks before seeing scores. Use task, language and query ID together. Keep separate flags for equivalent questions, shared facts, relevant passages and distractors. Preserve the differences between complete, partially screened and unscreened examples.

## Build the pruned copy

Read the original dataset without modifying it. Use split, dataset and row to join context and label files. Resolve each retained pair back to every original training occurrence across all three stages. Expand duplicate question groups and passage windows through source references. Map byte windows to their containing passages. For aggregate lexical matches, record the contributing occurrences and verify the shared sequences. Never assume a retrieval rank or window ID is a passage index.

| Condition | Action |
|---|---|
| Equivalent training question or retained shared answer fact | Drop the linked training rows in every split. |
| Passage overlap with either evaluation role | Mark the matching training passages for removal, regardless of training role. |
| Removal touches a KEEP span, breaks required evidence, changes answerability or leaves ambiguous supervision | Drop the row. |
| All marked passages can be removed safely | Keep the question and surviving passages in original order. |
| No passages remain | Drop the row. |

Apply all removals for a row together. A row deletion takes precedence over passage edits. Check support using the split's evidence groups, passage metadata, KEEP spans and SEARCH/ANSWER target. Some splits have empty groups even for answerable rows. The absence of a group label alone is insufficient. Preserve source identifiers such as `pos`. Remap zero-based passage indices in `spans` and any other positional metadata. Unchanged passage text keeps its original character offsets. Verify spans against the original substrings. Check truncation at 8,192 tokens, including newly visible content. Keep validation splits fixed.

Write a manifest with source revision, split, dataset, row, original passage index, content hash, matching evaluation IDs, review evidence, action, reason and old-to-new indices. Retain all reasons for a single deletion. Reconcile unique edits, rows, passages, tokens, answerability and class balance by stage. Verify joined keys, nonempty inputs and label integrity. Replay the frozen matches against the output and resolve any remaining flagged occurrences. Test duplicate sources, multi-hop support, partial removal, missing labels and repeated runs on small fixtures first.

## Run both arms

Use the [archived recipe](https://github.com/wiiiktor/chopper_demo/blob/0f7880fd82efdb219fff69ae5fb2d3008be16e71/chains/full_recipe.sh) and the same software, GPU configuration, seed (0), initialization and optimizer settings. Use separate output paths. Each arm continues from its own preceding stage with a fresh optimizer. Use one epoch per stage, one example per microbatch, four accumulation steps, encoder learning rate 3e-5 and head learning rate 1e-3.

| Stage | Full rows | Full optimizer updates | Schedule |
|---|---:|---:|---|
| Benchmark and Wikipedia chains | 54,000 | 13,500 | Cosine |
| Rerank set | 54,923 | 13,731 | Cosine |
| Final mix | 102,654 | 25,664 | Flat, then anneal over final 25% |

Use dataset revision `e9955f283acb389c6f7774621c1c60cca3aa27c2`, base revision `c5955035435e2bf121cde7f3c8863ef52ff35d82` and released revision `9b26726d3bc14d8382672b9e936f65747a36a7eb`. The author did not pin the original base revision. Record actual update counts and token exposure. One epoch on fewer rows changes the training budget and schedule length. A size-matched random removal control is a possible follow-up outside the two planned runs.

## Evaluation and reporting

Keep every evaluation question and candidate in place. Pin the task and wrapper versions, passage windows, candidate order, scoring and aggregation. For two-stage HotpotQA, use identical cached first-stage rankings and reranking rounds for all arms. Save per-query predictions and task metrics for each checkpoint. Check that the IDs and denominators match before comparing scores.

Report overall scores and paired differences by task, with separate results for flagged and unflagged questions and coverage counts. Preserve each task's official aggregation. For Wikipedia resample questions within each language and average the 16 language scores. Use the same sampled IDs for both arms in each paired bootstrap draw. Record the seed and number of draws, report 95% intervals and mark empty strata unavailable. Query resampling does not measure training-seed variability.

Interpret the difference as the effect of this specific pruning procedure, including changes in data volume and composition. The audit cannot rule out missed matches or overlap in pretraining.
