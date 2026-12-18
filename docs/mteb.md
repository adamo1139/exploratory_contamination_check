# Additional Chopper MTEB boards

The [Chopper repository](https://github.com/wiiiktor/chopper_demo) reports seven other reranking tasks and two retrieval pipelines. We use the [MTEB task definitions](https://docs.mteb.org/overview/available_tasks/retrieval/) to locate their question sets. This question review compares evaluation queries to the 136,977 Chopper training question groups. It does not rerun leaderboard scoring or compare document text. For document comparisons, see the [eight-task results](passage_review/README.md), [passage workflow](passages.md) and [English HotpotQA scores](hotpotqa/README.md).

| Task and dataset | Language | Split |
|---|---|---|
| [StackOverflowDupQuestions](https://huggingface.co/datasets/mteb/StackOverflowDupQuestions) | English | test |
| [RuBQReranking](https://huggingface.co/datasets/mteb/RuBQReranking) | Russian | test |
| [VoyageMMarcoReranking](https://huggingface.co/datasets/mteb/VoyageMMarcoReranking) | Japanese | test |
| [AlloprofReranking](https://huggingface.co/datasets/mteb/AlloprofReranking) | French | test |
| [AskUbuntuDupQuestions](https://huggingface.co/datasets/mteb/AskUbuntuDupQuestions) | English | test |
| [SyntecReranking](https://huggingface.co/datasets/mteb/SyntecReranking) | French | test |
| [T2Reranking](https://huggingface.co/datasets/mteb/T2Reranking) | Chinese | dev |
| [HotpotQAHardNegatives](https://huggingface.co/datasets/mteb/HotpotQA_test_top_250_only_w_correct-v2) | English | test |
| [HotpotQA-PLHardNegatives](https://huggingface.co/datasets/mteb/HotpotQA-PLHardNegatives) | Polish | test |

[RuBQ results and review decisions](rubq/README.md) · [Side-by-side matches](rubq/matches.md)

## 1. Prepare the query sets

In a separate embedding terminal, use the same environment variables and original `results/questions.json` as the Wikipedia run.

```bash
uv pip install pyarrow==20.0.0
python -u scripts/prepare_mteb.py
python scripts/embed_mteb.py --model Qwen/Qwen3-Embedding-8B --check
python scripts/embed_mteb.py --model tencent/KaLM-Embedding-Gemma3-12B-2511 --check
```

Preparation downloads just the queries and relevance tables to `$CHOPPER_DATA/mteb/`. Eight boards use the query IDs in their split’s relevance judgments. The pinned T2Reranking snapshot provides only queries, so we use all 5,908 unique dev IDs and record `selection=all_split_queries` in the manifest. Their coverage against the leaderboard relevance judgments is unverified. Each ID is prefixed with its task. Repeated text across tasks retains separate query identities. Eight Hub snapshots are pinned in the script. Syntec resolves to a commit on first download. Keep the per-task JSON locks alongside the cache for repeat runs. The revisions are audit snapshots. Equivalence to the exact historical leaderboard files remains unverified.

Inspect `results/mteb/manifest.json` for source commits, SHA-256 hashes and query counts. `normalized_matches.csv` covers the entire training question inventory independently of embedding rank. Lowercasing and joining Unicode word tokens follows the Wikipedia audit. Inspect punctuation-sensitive cases such as programming language names before treating them as duplicates. The check commands only inspect the cached inputs.

## 2. Embed in sequence after freeing the GPUs

Stop the Bison servers after the Wikipedia run finishes. Run each command separately in the embedding environment.

```bash
python -u scripts/embed_mteb.py --model Qwen/Qwen3-Embedding-8B
python -u scripts/embed_mteb.py --model tencent/KaLM-Embedding-Gemma3-12B-2511
```

Only new evaluation queries are embedded. Both stages use the same query instruction and replica layout as [Wikipedia](decontaminator.md). The training bank comes from the original `$CHOPPER_DATA/vectors/` files. The script excludes the trailing Wikipedia evaluation rows, promotes the FP16 training vectors to FP32 and renormalizes them on the GPU. Rounding can affect nearly tied rankings compared with recomputing in FP32. Top-20 IDs and scores go under `results/mteb/`.

## 3. Judge every candidate and export

Restart `python -u scripts/serve_bison.py` from the Bison environment. Once both replicas are ready, in the embedding terminal run

```bash
python scripts/judge_bison.py --root results/mteb --preview
python -u scripts/judge_bison.py --root results/mteb --workers 512
python scripts/evaluate_mteb.py
```

The client judges the union of both encoders' top five per query, using the same Bison prompt as Wikipedia. Identical request texts share one judgment. The SQLite checkpoint is isolated under `results/mteb/bison/<run>/`. Rerunning the judge command resumes pending requests.

- `boards.csv` reports per-task query counts, normalized overlaps, Bison flags, cross-language flags and encoder contributions. Each query counts once per board if any pair receives SAME.
- `pairs.csv` keeps every candidate with ranks, scores, probabilities and training sources. `review.csv` selects SAME, UNCERTAIN and normalized matches, ordered by task and descending SAME probability.
- Training language is inferred from the reranking source suffix or the English QA collection. Mixed sources with conflicting tags are unknown. Treat flags as review candidates. The Wikipedia sample showed that even high-confidence decisions can confuse entities.
- Chopper discloses HotpotQA training data. The `hotpot_source` field identifies candidates with at least one `hpq` or `hotpot` training reference. Membership in those collections alone never triggers a match. Keep English and Polish HotpotQA counts separate because translated queries can represent the same underlying item.

## Completed question review

[Results and side-by-side matches across all nine boards](mteb_review/README.md) cover 2,984 SAME and 833 UNCERTAIN pairs.
