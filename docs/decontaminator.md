# Question-only LLM Decontaminator

This adapts [Yang et al.](https://arxiv.org/abs/2311.04850) and the [LMSYS reference code](https://github.com/lm-sys/llm-decontaminator/tree/931834aa0990d9558a06c5d34daf4ad3852a72ae). Their [retriever](https://github.com/lm-sys/llm-decontaminator/blob/931834aa0990d9558a06c5d34daf4ad3852a72ae/vector_db.py) ranks training examples by cosine similarity for each test example. Their [judge](https://github.com/lm-sys/llm-decontaminator/blob/931834aa0990d9558a06c5d34daf4ad3852a72ae/llm_detect.py) evaluates each retrieved pair independently.

Here every test question qualifies, including questions without a matched KEEP passage. This is a separate experiment from the 927-candidate audit. It uses cached multilingual neighbors and OpenRouter Luna with low reasoning in place of the reference defaults. The optional `--mode knowledge` follows the [knowledge prompt](https://github.com/lm-sys/llm-decontaminator/blob/931834aa0990d9558a06c5d34daf4ad3852a72ae/detect_instruct.py) including its instruction to ignore names. The default `factual` mode preserves entities and constraints for Wikipedia questions. Each mode needs its own judgments.

## Run

Use the [setup guide](reproduce.md) through `python experiments/audit.py` and `python -u experiments/semantic.py --bge`, or reuse matching `results/questions.json` and `results/bge_top20.npz` from the same run. No passage index is needed.

```bash
python scripts/decontaminate.py
PYTHONPATH=scripts python -m unittest discover -s tests -p 'test_decontaminate.py' -v
```

The default is an offline preview. Set `--top-k` from 1 to 20 and optionally `--encoder e5` if its cache is available. The BGE top-one preview produced 24,000 pairs and 23,997 distinct requests. Retries can increase the actual HTTP request count.

The following commands **send both question texts to OpenRouter and incur charges**. Supply `OPENROUTER_API_KEY` via the environment or local .env file. The first command limits the pilot to 15 new pairs. The second resumes the full run with 15 workers.

```bash
python -u scripts/decontaminate.py --run --limit 15
python -u scripts/decontaminate.py --run
```

## Outputs

Each preview or run writes under `results/decontaminator/<encoder>-<mode>-k<k>/`. The shared progress file caches successful calls by request hash. Run one process at a time. Identical texts can share a verdict while retaining separate language and query IDs.

- `database.jsonl` holds each test question and its ranked training questions, scores, IDs and aligned verdicts. A missing verdict is null. A single true verdict marks a query matched. A negative requires all k verdicts to be false.
- `summary.json` counts pairs, queries, flagged groups and original rows. Check judged pairs against total pairs before reporting a completed run.
- `matches.csv` lists individual positive verdicts. `flagged_rows.csv` maps each flagged normalized group back to every original training file and one-based line for review. Source datasets stay unchanged.

A pair can share a result despite different wording, and shared topics can confuse the judge. Inspect the positive pairs before excluding rows.

## Run the local audit on eight RTX 3090 Ti cards

Run the Python scripts from the project root, one stage at a time. This workflow uses local vLLM servers. Skip the OpenRouter commands above.

Use the [base requirements](reproduce.md) plus `uv pip install accelerate==1.11.0`. Copy `results/questions.json` from the preparation step in `experiments/audit.py` if you use another machine. Git ignores this file. Set `CHOPPER_DATA` in both terminals to the same writable directory with roughly 90 GB free. It defaults to `./data`. Model weights go under `$CHOPPER_DATA/models` unless you set `AUDIT_MODEL_CACHE`.

### 1. Embed with eight Qwen3 replicas

```bash
python -u scripts/embed_questions.py --model Qwen/Qwen3-Embedding-8B
```

Both stages use all visible GPUs by default. Remove any earlier `CUDA_VISIBLE_DEVICES=0` override to use all eight. Qwen3 uses one GPU per replica. KaLM splits layers across consecutive pairs of visible GPUs and requires an even GPU count. Append `--dry-run` to print the assignments without downloading weights.

The parent downloads the pinned checkpoint once before launching replicas. Replicas draw length-grouped blocks of training, test and control questions from a shared queue, prioritizing blocks with more characters. Completed blocks of up to 1,024 FP32 vectors persist under `$CHOPPER_DATA/vectors/checkpoints/<encoder>/`. Rerun the same command with the same batch size and GPU count to resume. After the workers exit, the script restores input order and runs global retrieval on the first visible GPU.

[scripts/embed_questions.py](../scripts/embed_questions.py) downloads the pinned [Belebele](https://huggingface.co/datasets/facebook/belebele) files if missing. Append `--check-data` to validate existing local files without loading weights. Use `--batch 8` to reduce memory use if needed.

### 2. Embed with four KaLM replicas

```bash
python -u scripts/embed_questions.py --model tencent/KaLM-Embedding-Gemma3-12B-2511
```

KaLM checks for Qwen3 outputs before loading. Both runs use BF16, last-token pooling and an English retrieval instruction on the query side. Each saves FP16 vectors in training then test order under `$CHOPPER_DATA/vectors/`. The files retain the identifiers `qwen8` and `kalm12` for cache compatibility.

- `results/<encoder>_top20.npz` contains the test rankings against Chopper training questions alone.
- `results/<encoder>_belebele.csv` records recall at 1, 5 and 20 for 900 questions in each of 15 languages. This separate check adds 900 English originals to the 136,977 training groups temporarily and measures recovery of aligned question IDs.

### 3. Start the W8A8 judge

Count unique pending requests offline with `python scripts/judge_pairs.py --preview`. In a separate terminal with a recent vLLM installation, run the following command.

```bash
python scripts/serve_judge.py
```

[scripts/serve_judge.py](../scripts/serve_judge.py) checks for both sets of outputs. The [Qwen3.6 35B INT8 W8A8 checkpoint](https://huggingface.co/Avesed/Qwen3.6-35B-A3B-INT8-W8A8) has about 37 GiB of weights. The client distributes requests across two independent vLLM servers (external DP=2). Each server uses PP=4 and TP=1. GPUs 0–3 serve port 8000 and GPUs 4–7 serve port 8001 on localhost. Both processes use `NCCL_P2P_LEVEL=SYS` and `VLLM_SKIP_P2P_CHECK=1`. Restart existing servers for these settings to take effect. Use `--dry-run` to inspect the commands. Wait for both servers to report readiness in `results/vllm/logs/`.

### 4. Validate the judge

In the embedding environment with both servers ready, run `python -u scripts/validate_judge.py`. Use `--preview` for an offline count. The script sends 80 pairs in both orders (160 requests) using the production prompt and settings, with 16 client workers. Each pair stays on one replica for both orders. Only the two questions are sent as input.

[scripts/judge_cases.tsv](../scripts/judge_cases.tsv) contains 16 evaluation questions paired with authored variants plus 16 extra negatives. The expected labels are authored checks, without independent human verification. The set tests translations, paraphrases, changed details, missing context, intermediate facts, reversed relations and coincidental shared answers. It deliberately overrepresents difficult examples. Scores here cannot estimate the contamination rate or production precision.

Inspect false SAME decisions and order disagreements in `results/validation/<run>/verdicts.tsv` before proceeding. The separate `summary.json` reports a confusion matrix, SAME precision and recall, and per-category counts for each direction. Validation never updates the production checkpoint.

### 5. Judge candidate pairs

In the audit terminal, run a pilot and then resume the remaining requests.

```bash
python -u scripts/judge_pairs.py --limit 100
python -u scripts/judge_pairs.py
```

[scripts/judge_pairs.py](../scripts/judge_pairs.py) merges the top five training IDs per encoder for each test question and reuses judgments for identical text pairs. Only question text goes to the judge. Thinking is disabled. The judge returns SAME, DIFFERENT or UNCERTAIN. Use `--workers` to change the default of 512 concurrent requests across both servers. Each server allows up to 256 active sequences. The client refills each replica’s queue as requests finish. It retries connection errors, timeouts, interrupted responses and HTTP 408, 429, 502, 503 or 504 up to five times with a fresh connection and increasing delays. On persistent failure it stops adding work and commits successful in-flight verdicts. Check both replicas and rerun the same command to resume from `results/vllm/<run>/progress.sqlite`.

### 6. Evaluate offline

Stop the servers with Ctrl+C after judging finishes.

```bash
python scripts/evaluate_matches.py
```

[scripts/evaluate_matches.py](../scripts/evaluate_matches.py) checks that every pair has a verdict. It writes `review.csv` with SAME and UNCERTAIN pairs and `summary.json` with counts for each encoder and their union beside the checkpoint. A query counts as matched if at least one pair received SAME.

## Independent Bison-1 run

[Base Labs Bison-1](https://huggingface.co/baselabs/bison-1) is a 31B BF16 Gemma 4 decision model. Use a vLLM build with [native slot decision support](https://docs.vllm.ai/en/latest/models/structured_decisions_models/). The server checks for the decision class and its PP capability before downloading weights. Live PP=4 operation on Ampere still needs verification. A plain Gemma chat server cannot substitute for the decision endpoint.

On the GPU host, stop the old judge and activate the serving environment. Run `python scripts/serve_bison.py --check` and `python scripts/serve_bison.py --dry-run`. If the check succeeds, `python -u scripts/serve_bison.py --replace-qwen` deletes the dedicated Qwen3.6 judge cache under `AUDIT_MODEL_CACHE` after checking the Bison revision and local ports. It keeps both embedding caches and all audit results. Omit the replacement flag to keep both checkpoints. The Bison download is about 65.4 GB. Two independent servers each use four GPUs with TP=1 and write logs under `results/bison/logs/`.

Once both servers are ready, in the embedding environment run

```bash
python scripts/judge_bison.py --preview
python -u scripts/judge_bison.py --workers 512
python scripts/compare_judges.py
```

The client builds the full union of the two top-five rankings, including every prior negative and uncertain case. It deduplicates identical request bodies and checkpoints the three probabilities per request under `results/bison/<run>/`. Rerunning skips saved decisions. The decision rubric explicitly addresses independent interpretation of incomplete references. Only the comparison script reads Qwen's verdicts.

The comparison requires complete runs. It writes all candidate pairs and probabilities to `pairs.csv`, the 3×3 cross-tabulation to `summary.json` and a shuffled sample of up to 50 pairs per cell to `blind.csv`. Review the questions before opening `answer_key.csv`. Include agreements, especially pairs both models rejected. The sample is stratified, so each reviewed pair has weight population divided by sample size within its cell. To estimate the pair-level false-negative rate among retrieved candidates, divide the weighted independently confirmed equivalents Qwen missed by all weighted confirmed equivalents. Define whether UNCERTAIN counts as a miss before scoring. A small sample from a large double-negative cell can leave considerable uncertainty. This analysis cannot measure missed retrievals outside both encoders’ top five.
