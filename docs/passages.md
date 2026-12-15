# Independent passage scan

This scan compares evaluation document text with all nonblank Chopper training passage text, including context outside KEEP spans. It uses no question rankings, question verdicts or recorded answers. The earlier Wikipedia [evidence experiment](README.md) searched KEEP excerpts. The [nine-board question review](mteb_review/README.md) reports a different measurement.

## Prepare once

On the rig, use the [embedding environment](decontaminator.md) with PyArrow, the original Wikipedia `results/questions.json`, and the [MTEB question inventory and manifest](mteb.md). Check available space on the volume holding `CHOPPER_DATA`. All stages default to `$CHOPPER_DATA/passages` and accept the same `--root PATH` override.

```bash
cd ~/projects/chopper/exploratory_contamination_check
source /media/nvme_2tb/chopper/env.sh
source /media/nvme_2tb/chopper/envs/embedding/bin/activate
df -h "$CHOPPER_DATA"
python -u prepare_passages.py
python embed_passages.py --model qwen8 --check
```

Preparation fetches missing context files from the pinned Chopper training revision, the Wikipedia test files, and MTEB corpus shards. It records source revisions and coverage in `manifest.json`. The original [T2 dev snapshot](https://huggingface.co/datasets/mteb/T2Reranking/tree/01af479ed1dd2399546dc7bcc913f3088eaa2aef) contains queries alone. The script resolves [T2Reranking](https://huggingface.co/datasets/mteb/T2Reranking) again and saves its new revision after verifying alignment. It stops on changed query text, inconsistent qrel IDs or missing selected corpus IDs. Preserve `t2_revision.txt` to repeat the run.

By default, the scan includes all ten boards and only documents with positive relevance scores. It uses the corpus text field without separate titles. For a separate run including distractors, supply `--include-negatives --root "$CHOPPER_DATA/passages-all"` during preparation and use that root throughout. To select boards, use e.g. `--boards RuBQReranking WikipediaRerankingMultilingual`. HotpotQA coverage follows the published qrels. No first-stage retriever is rerun.

- `inventory.db` preserves every source reference, including repeated text, in the train and evaluation tables. The locations table maps windows to documents with zero-based UTF-8 byte offsets.
- `exact.csv` lists full-text matches after Unicode NFKC normalization, case folding and whitespace collapse, with a verbatim indicator. Check short and boilerplate matches separately. This list is independent of embedding rank.
- Long passages are split into overlapping windows up to 1,100 UTF-8 bytes with at least 180 bytes of overlap. Identical windows share a vector within each side. The check command prints counts and estimated checkpoint space per 4,096 dimensions. Allow additional room for model weights, both sets of checkpoints, the inventory and review outputs.

## Retrieve one model at a time

Free the GPUs before each stage. The first command uses one Qwen3 replica per card. The second uses one KaLM replica per GPU pair. Both reuse the pinned question encoder versions with a passage-specific instruction. Model inference and similarity search require CUDA.

```bash
python -u embed_passages.py --model qwen8
python -u embed_passages.py --model kalm12
python judge_passages.py --preview
```

Replicas pull pending blocks from a shared queue, largest total character count first. Each worker reports global progress for this invocation and its own rows per second. Restarting an older static run redistributes unfinished blocks across all available replicas. Wait for old workers to exit before restarting. A partially computed block starts over.

Rerun the same embedding command with the same visible cards and batch size to reuse completed FP16 blocks. The default batch size is eight. Lower it with `--batch 4` if needed. Retrieval streams the training blocks through the first visible GPU, renormalizes in FP32 and saves the five best training windows per evaluation window per model. A long document can contribute multiple windows. Preview counts the unjudged union across both encoders offline.

## Judge and export

Start the existing Bison replicas in a separate terminal after retrieval finishes.

```bash
cd ~/projects/chopper/exploratory_contamination_check
source /media/nvme_2tb/chopper/env.sh
source /media/nvme_2tb/chopper/envs/bison/bin/activate
ulimit -n 65536
python -u serve_bison.py
```

Once both replicas are ready, return to the embedding terminal. Start with a pilot and inspect the output before continuing.

```bash
ulimit -n 65536
python -u judge_passages.py --run --limit 500
python judge_passages.py --export
```

To resume and export the complete run, use

```bash
python -u judge_passages.py --run
python judge_passages.py --export
```

The client defaults to 512 concurrent requests across two local servers. Each pair is judged for a shared specific claim or substantially duplicated content across languages. SAME can mean a single common fact within otherwise different passages. Treat these labels as candidates for review.

The printed Bison directory contains the SQLite checkpoint and exports. `review.csv` contains SAME and UNCERTAIN pairs, both texts, ranks, similarities and Bison scores. Join `eval_window` and `train_window` to the respective `chunk` columns in `evaluation_refs.csv` and `train_refs.csv`. The latter records the training question group, source file, one-based line and zero-based passage index. `boards.csv` counts distinct query and corpus IDs with any SAME window, separately by board, language and relevance. Check `pending_global` before using partial results. The exact and semantic outputs can overlap.

## Fresh symmetric Qwen run

Use the original completed inventory as a read-only input. This variant makes a separate copy under `$CHOPPER_DATA/passages_body` and creates fresh vector checkpoints. It reuses evaluation windows and rebuilds training windows from the original documents. The original Qwen and KaLM outputs remain available for comparison.

```bash
BODY="$CHOPPER_DATA/passages_body"
python -u prepare_body_passages.py --root "$BODY"
python embed_passages.py --root "$BODY" --model qwen8 --check
python -u embed_passages.py --root "$BODY" --model qwen8 --batch 8
```

Preparation runs once. Resume with just the final command. Use the same root for any later KaLM and Bison stages. The judge requires both rankings from the same inventory and encoding mode.

The encoder receives plain text on both sides with whitespace collapsed. Training windows start after standalone `<src>…</src>` metadata or a likely title line up to 200 characters on the sources listed in `prepare_body_passages.py`. If a document appears in multiple sources, one titled source is sufficient. There must be a nonempty body. Untagged TriviaQA and web text retain their first line unless the same text also occurs in a titled source. Heading detection is heuristic. The original documents remain in `docs` and `removed_prefix` records skipped byte lengths. Similarity distributions can shift when instructions change.

For a separate text check, run `python compare_passage_bodies.py` against the original inventory. It tests full texts and removal of one short first line across all sources. The broader rule can remove real content, so inspect the removed line. In `body_summary.csv` the verbatim, normalized and word-token counts are cumulative distinct queries per board and relevance class. Punctuation differences can change meaning. The final column counts normalized matches with the same reviewed training question group. Inspect `body_matches.csv` for source rows and review categories. A matching group alone does not establish KEEP supervision.
