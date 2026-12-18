# Independent passage scan

This scan compares evaluation document text with all nonblank Chopper training passage text, including context outside KEEP spans. It uses no question rankings, question verdicts or recorded answers. The earlier Wikipedia [evidence experiment](README.md) searched KEEP excerpts. The [nine-board question review](mteb_review/README.md) reports a different measurement.

The [completed Wikipedia review](wikipedia/passages/README.md) used Qwen3-Embedding-8B with symmetric passage bodies and Bison. Start with the positive inventory, prepare the [symmetric body inventory](#fresh-symmetric-qwen-run) and then [run Wikipedia separately](#finish-one-benchmark-with-qwen-and-bison). The two-encoder instructions below describe an optional extension.

See also [reviewed results for eight other tasks](passage_review/README.md), [English HotpotQA candidates](hotpotqa/README.md#uibk-top-100-candidates) and [training data filters](datasets.md).

## Prepare once

On the rig, use the [embedding environment](decontaminator.md) with PyArrow, the original Wikipedia `results/questions.json`, and the [MTEB question inventory and manifest](mteb.md). Check available space on the volume holding `CHOPPER_DATA`. All stages default to `$CHOPPER_DATA/passages` and accept the same `--root PATH` override.

```bash
cd ~/projects/chopper/exploratory_contamination_check
source /media/nvme_2tb/chopper/env.sh
source /media/nvme_2tb/chopper/envs/embedding/bin/activate
df -h "$CHOPPER_DATA"
python -u scripts/prepare_passages.py
python scripts/embed_passages.py --model qwen8 --check
```

Preparation fetches missing context files from the pinned Chopper training revision, the Wikipedia test files, and MTEB corpus shards. It records source revisions and coverage in `manifest.json`. The original [T2 dev snapshot](https://huggingface.co/datasets/mteb/T2Reranking/tree/01af479ed1dd2399546dc7bcc913f3088eaa2aef) contains queries alone. The script resolves [T2Reranking](https://huggingface.co/datasets/mteb/T2Reranking) again and saves its new revision after verifying alignment. It stops on changed query text, inconsistent qrel IDs or missing selected corpus IDs. Preserve `t2_revision.txt` to repeat the run.

By default, the scan includes all ten boards and only documents with positive relevance scores. It uses the corpus text field without separate titles. For a separate run including distractors, supply `--include-negatives --root "$CHOPPER_DATA/passages-all"` during preparation and use that root throughout. To select boards, use e.g. `--boards RuBQReranking WikipediaRerankingMultilingual`. HotpotQA coverage follows the published qrels. No first-stage retriever is rerun.

- `inventory.db` preserves every source reference, including repeated text, in the train and evaluation tables. The locations table maps windows to documents with zero-based UTF-8 byte offsets.
- `exact.csv` lists full-text matches after Unicode NFKC normalization, case folding and whitespace collapse, with a verbatim indicator. Check short and boilerplate matches separately. This list is independent of embedding rank.
- Long passages are split into overlapping windows up to 1,100 UTF-8 bytes with at least 180 bytes of overlap. Identical windows share a vector within each side. The check command prints counts and estimated checkpoint space per 4,096 dimensions. Allow additional room for model weights, both sets of checkpoints, the inventory and review outputs.

## Retrieve one model at a time

Free the GPUs before each stage. The first command uses one Qwen3 replica per card. The second uses one KaLM replica per GPU pair. Both reuse the pinned question encoder versions with a passage-specific instruction. Model inference and similarity search require CUDA.

```bash
python -u scripts/embed_passages.py --model qwen8
python -u scripts/embed_passages.py --model kalm12
python scripts/judge_passages.py --preview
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
python -u scripts/serve_bison.py
```

Once both replicas are ready, return to the embedding terminal. Start with a pilot and inspect the output before continuing.

```bash
ulimit -n 65536
python -u scripts/judge_passages.py --run --limit 500
python scripts/judge_passages.py --export
```

To resume and export the complete run, use

```bash
python -u scripts/judge_passages.py --run
python scripts/judge_passages.py --export
```

The client defaults to 512 concurrent requests across two local servers. Bison estimates the fraction of shared distinct factual claims relative to the larger claim count. Translations and paraphrases count equally. SAME requires at least 90%, PARTIAL covers 20% up to but excluding 90%, and DIFFERENT covers less than 20%. UNCERTAIN covers insufficient context or no claims in either excerpt. For example, four shared claims across excerpts of four and ten claims give 40% (PARTIAL). These percentages describe content overlap. The returned probabilities describe confidence in each label. Treat these labels as candidates for review.

The printed Bison directory contains the SQLite checkpoint and exports. `review.csv` contains SAME, PARTIAL and UNCERTAIN pairs, both texts, ranks, similarities and Bison scores. Join `eval_window` and `train_window` to the respective `chunk` columns in `evaluation_refs.csv` and `train_refs.csv`. The latter records the training question group, source file, one-based line and zero-based passage index. `boards.csv` counts distinct query and corpus IDs for SAME, PARTIAL and their deduplicated union, separately by board, language and relevance. Check `pending_global` before using partial results. The exact and semantic outputs can overlap.

## Fresh symmetric Qwen run

Use the original completed inventory as a read-only input. This variant makes a separate copy under `$CHOPPER_DATA/passages_body` and creates fresh vector checkpoints. It reuses evaluation windows and rebuilds training windows from the original documents. The original Qwen and KaLM outputs remain available for comparison.

```bash
BODY="$CHOPPER_DATA/passages_body"
python -u scripts/prepare_body_passages.py --root "$BODY"
python scripts/embed_passages.py --root "$BODY" --model qwen8 --check
python -u scripts/embed_passages.py --root "$BODY" --model qwen8 --batch 8
```

Preparation runs once. Resume with just the final command. Use the same root for any later KaLM and Bison stages. The default judge uses both rankings from the same inventory and encoding mode. Use `--qwen-only` for Qwen candidates alone.

The encoder receives plain text on both sides with whitespace collapsed. Training windows start after standalone `<src>…</src>` metadata or a likely title line up to 200 characters on the sources listed in `scripts/prepare_body_passages.py`. If a document appears in multiple sources, one titled source is sufficient. There must be a nonempty body. Untagged TriviaQA and web text retain their first line unless the same text also occurs in a titled source. Heading detection is heuristic. The original documents remain in `docs` and `removed_prefix` records skipped byte lengths. Similarity distributions can shift when instructions change.

For a separate text check, run `python scripts/compare_passage_bodies.py` against the original inventory. It tests full texts and removal of one short first line across all sources. The broader rule can remove real content, so inspect the removed line. In `body_summary.csv` the verbatim, normalized and word-token counts are cumulative distinct queries per board and relevance class. Punctuation differences can change meaning. The final column counts normalized matches with the same reviewed training question group. Inspect `body_matches.csv` for source rows and review categories. A matching group alone does not establish KEEP supervision.

## All published candidates

Review both full and partial matches for **any** evaluation candidate. Translated or paraphrased content qualifies regardless of the question match, relevance score or KEEP label. A single shared window is a review candidate. Check its surrounding context before excluding a question.

Run in the embedding environment with the cached board data. Preparation reads the original symmetric inventory and writes a new inventory. It can run while the original model is embedding. Keep both inventories and the source FP16 checkpoints.

```bash
export BODY="$CHOPPER_DATA/passages_body"
export TASK=WikipediaRerankingMultilingual
export ALL="$CHOPPER_DATA/passages_wikipedia"
df -h "$CHOPPER_DATA"
python -u scripts/prepare_all_passages.py --source "$BODY" --root "$ALL" --only "$TASK"
python -u scripts/compare_passage_bodies.py --root "$ALL"
```

Use a separate output directory per benchmark. The pinned HotpotQA files provide only relevant passages for both languages. Running preparation across all tasks without extra rankings stops there. The English audit used the released UIBK top 100. We lacked the Polish candidate list.

Preparation combines the pinned relevance rows with published top-ranked lists where available. It verifies the original positives, checks references against the corpus and stops if a task has no distractors. Candidates without an explicit judgment get a null score. The manifest records coverage per dataset. This scope includes the published candidate pool, which may differ from the passages a particular retriever actually presented to Chopper. The `any` rows in `body_summary.csv` count distinct evaluation questions across all relevance categories.

Once the original symmetric Qwen run has saved `qwen8.npz`, validate its fingerprint and checkpoint paths before GPU work.

```bash
python scripts/embed_passages.py --model qwen8 --root "$ALL" --reuse "$BODY" --check
python -u scripts/embed_passages.py --model qwen8 --root "$ALL" --reuse "$BODY" --batch 8
```

The incremental run preserves existing rankings, remaps their training window IDs and searches only new evaluation windows against the original training vectors. The defaults assume an original batch of eight with eight Qwen replicas or four KaLM replicas. Override with `--source-batch` and `--source-replicas` if needed. Window IDs belong to one inventory. Do not copy ranking files between roots.

If KaLM has no completed symmetric run, embed it once on the combined inventory after Qwen finishes. If it already has a completed symmetric run, use the same reuse flags as Qwen.

```bash
python -u scripts/embed_passages.py --model kalm12 --root "$ALL" --batch 8
python scripts/judge_passages.py --root "$ALL" --preview
```

Use `--root "$ALL"` on all subsequent judging and export commands. The Bison prompt change creates a separate verdict cache. In `queries.csv`, each task, language and question ID appears once. The `any_hit` flag retains the SAME count across all relevance categories. Use `partial_hit` for PARTIAL and `union_hit` for either. A query can have both labels on different pairs. Count partial-only queries with `partial_hit=1` and `any_hit=0`. `pending_global` must be zero for complete coverage. In `boards.csv`, blank relevance denotes unjudged candidates. Deduplicate lexical and semantic matches by task, language and question ID when combining reviews.

### Review one benchmark at a time

After preparing the combined inventory and finishing the symmetric positive run, use this command in place of the single incremental embedding command.

```bash
python -u scripts/embed_passages.py --model qwen8 --root "$ALL" --reuse "$BODY" --batch 8 \
    --by-board --first HotpotQAHardNegatives RuBQReranking
```

The named tasks run first, then all remaining tasks in alphabetical order. Each task searches its new windows against the full training bank, so this trades some extra model loads and training vector reads for earlier results. Shared windows are searched once. Rerun the same command after interruption. Completed task rankings are cached in `$ALL/boards/qwen8/`. A completed combined ranking can also supply the reports without another GPU run.

Each task CSV contains the highest scoring window pair per language, question and relevance category. The terminal prints distinct question counts for each threshold. Distractors include negatives and unjudged candidates. Additional counts only questions whose distractor meets the threshold while no positive does. The union counts each question once. These are review candidates, and cosine similarity alone does not establish semantic equivalence. After the last task the usual combined ranking is ready for downstream processing.

### Finish one benchmark with Qwen and Bison

Use a separate directory for Wikipedia and the completed symmetric Qwen run. Preparation keeps the original window order for checkpoint reuse and loads candidate lists only for Wikipedia. All languages are included. Skip preparation when resuming an existing task inventory.

```bash
TASK=WikipediaRerankingMultilingual
BODY="$CHOPPER_DATA/passages_body"
ALL="$CHOPPER_DATA/passages_wikipedia"
python -u scripts/prepare_all_passages.py --source "$BODY" --root "$ALL" --only "$TASK" &&
python -u scripts/embed_passages.py --model qwen8 --root "$ALL" --reuse "$BODY" --only "$TASK" &&
python scripts/judge_passages.py --root "$ALL" --only "$TASK" --qwen-only --preview
```

Start Bison in the serving environment after embedding exits. Once both replicas are healthy, run in the embedding environment.

```bash
python -u scripts/judge_passages.py --root "$ALL" --only "$TASK" --qwen-only --run --workers 512
python scripts/judge_passages.py --root "$ALL" --only "$TASK" --qwen-only --export
```

Bison reviews the five nearest training windows per distinct evaluation window, including reused positive windows and new candidates. There is no cosine cutoff. Rankings come from `boards/qwen8/<task>.complete.npz`. The top-one CSV is only a preview. Verdicts are reusable across tasks and encoder selections within the same inventory and judge configuration. Reports under `bison/<fingerprint>/<task>/qwen8/` cover the selected task alone. Repeat the run command to resume. Verify zero pending pairs at export.

Use `--top-k 3` with `--preview`, `--run` or `--export` to select the first three neighbors per encoder before deduplication. The default is five. All depths share verdicts. Smaller exports go in separate subdirectories such as `top3/`. Exporting a smaller depth from a completed run requires no inference. Check pending counts separately for each depth before comparing results.

### Resume the remaining passage scans on rigga

With the existing per-task inventories, run `bash scripts/resume_passages.sh --preview`
to count remaining Qwen top-five pairs. Start `scripts/serve_bison.py` in the
Bison environment, then run `bash scripts/resume_passages.sh --run` in a second
terminal. The launcher activates the embedding environment, waits for both
replicas, resumes VoyageMMarco first and exports each task after judging.
It skips Wikipedia. Append `--skip-t2` to either command to defer T2Reranking without changing its cached results. It reports missing inventories or rankings separately.

For Polish HotpotQA, when combined rankings are missing, the launcher selects
the relevant passages from the original `passages_body/qwen8.npz` rankings.
Zero pending pairs there means only that the relevant passages have been
processed. The Polish distractor scan still requires the candidate list.
English HotpotQA includes unjudged UIBK candidates. Preserve that distinction
when reviewing the exports.

### Export saved decisions while Bison runs

From the audit checkout on machina, run `python -u reviews/snapshot_passages.py adamo@adamo-rigga`.
The command sends the exporter through SSH, reads a separate SQLite backup for each
task and transfers the reports. It skips Wikipedia, T2 and tasks without saved
decisions. Use `--only RuBQReranking` to pull just one task.

Under `results/passage_review/mteb_bison/<task>/<run>-<done>/`, review
`same.csv` (all SAME), `partial_high.csv` (PARTIAL ≥ 0.80) and
`partial_medium.csv` (PARTIAL ≥ 0.50 and < 0.80). These are candidate pairs.
The raw reports include lower-confidence flags. Use `status.json` for the
number of completed pairs and scope. A later snapshot with more decisions
contains the earlier pairs too. Compare window IDs within the same task and
run before reviewing additional pairs. Repeating an unchanged snapshot
preserves the local review files.

### Check the published passage counts

Run this from the repository root with Python 3. The [eight-task report](passage_review/README.md) counts each question once per task and language. The question CSV includes only questions with candidates. The full evaluation denominators come from the [question inventory](questions.md#question-results-by-evaluation-set).

```bash
python - <<'PY'
import csv
from collections import Counter
from pathlib import Path

root = Path("docs/passage_review")
with (root / "decisions.csv").open() as f:
    labels = Counter(row["review"] for row in csv.DictReader(f))
with (root / "candidate_queries.csv").open() as f:
    rows = list(csv.DictReader(f))
assert all(int(r["pending_reviews"]) == int(r["bison_pairs_pending_global"]) == 0 for r in rows)
assert len(rows) == len({(r["task"], r["language"], r["qid"]) for r in rows})
hits = [r for r in rows if int(r["same"]) or int(r["partial"])]
print(sum(labels.values()), labels)
print("Any overlap", len(hits))
print("At least one SAME", sum(int(r["same"]) > 0 for r in hits))
print("Relevant passage", sum(int(r["positive"]) for r in hits))
print(Counter(r["task"] for r in hits))
PY
```

To merge local review batches, use `python reviews/merge_passage_reviews.py` with the original snapshot folders and reviewer files in `results/passage_review/mteb_bison/sol/`. If multiple snapshots exist for a task, select one per task in `adjudication/snapshots.json` under that same base directory. The [published manifest](passage_review/snapshots.json) records the exact selection. The published CSVs suffice for the recount above.
