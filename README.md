# exploratory_contamination_check

Exploratory cross-language audit of Chopper 0.31B on WikipediaRerankingMultilingual. Similarity scores are screening signals, not estimates of contamination.

Set `CHOPPER_DATA` to a directory containing `chopper_demo` and `WikipediaRerankingMultilingual`. Include only the 15 training ctx/qw pairs from stages 1–3 and all 64 evaluation Parquet files. Run `python audit.py` first. Run from this directory. The downloaded training snapshots use wiiiktor/chopper_demo at e9955f283acb389c6f7774621c1c60cca3aa27c2 and mteb/WikipediaRerankingMultilingual test Parquets identical to MTEB revision 803771c366038ed587b21e3d8fe25f8f73134fad.

## Optional CUDA comparison

With the existing results/questions.json and a CUDA-enabled PyTorch environment, run

```sh
USE_TF=0 python -u semantic.py --bge && python review.py bge
```

This downloads the pinned BAAI/bge-m3 checkpoint under the external data directory and writes separate bge_* results. Uses Transformers, torch, NumPy, PyArrow and faiss-cpu. CUDA handles the encoder, CPU handles exact search. Both sides use normalized CLS embeddings with no prompt. Length cap is 512 tokens. Inspect the printed length-limit count.

## Reproduce the CPU runs

```sh
python audit.py
python -u lexical.py
OPENBLAS_NUM_THREADS=5 python -u semantic.py
OPENBLAS_NUM_THREADS=5 python review.py
```

The Linux lexical run uses fork and six workers. It reads only ctx files. See [the author's implementation](https://github.com/wiiiktor/chopper_demo/blob/1926ace00d4e20b04994b1ac3acf933948e4ef2c/scripts/rr/mteb_submission/leak_check.py). The E5 run uses ONNX Runtime, tokenizers, NumPy, PyArrow and faiss-cpu. The predownloaded e5-small directory holds the tokenizer files, config and model_qint8_avx512_vnni.onnx from intfloat/multilingual-e5-small revision 614241f622f53c4eeff9890bdc4f31cfecc418b3, onnx subdirectory. Symmetric question matching uses the query prefix on both sides, masked mean pooling and L2 normalization.

## Reading results

- lexical.csv breaks down distinct documents by scope, language and relevance. Original includes stages 1 and 3. All adds stage 2. Each source row is independent. Short documents of 4–7 words require a complete match. Shorter ones count in docs and skipped. Columns any, half_union and half_single count documents with a hit, at least half the distinct grams across all training passages, and at least half within one training passage, respectively.
- lexical_hits.csv maps each matched document to a training file, one-based line and zero-based passage index. Per-file hits JSONL contains the zero-based corpus position in sorted Parquet order, train line, passage index and actual shared strings.
- questions.json holds [training groups, test queries]. Each group contains the first raw question and all [file, line, dataset, row] references grouped by lowercased word tokens. Test queries are [language, id, question]. IDs repeat across languages.
- e5_review.jsonl contains all 20 neighbors per test row in descending cosine order as [score, training group index, question]. e5_nearest.csv contains the top match, its first training answer, provenance and the positive test passage. The first training example may have different context from other occurrences. e5_summary.csv reports descriptive score statistics. Thresholds are uncalibrated.
- e5.npy stores normalized vectors in training then test order. e5_top20.npz stores scores and training indices in test order. review.py checks a sample against direct dot products.

Similarity suggests candidates for review. Shared topics, different relations, and different answers can all score highly. These checks cover published fine-tuning data only.

## Evidence and question checks

Run these in order, from the project directory after the corresponding question searches.

```sh
python compare.py
python sample.py
python evidence.py
python exposure.py
OPENBLAS_NUM_THREADS=8 python -u passage_search.py
python exposure.py e5
# Optional BGE comparison on a CUDA host
USE_TF=0 python -u passage_search.py --bge
python exposure.py bge
```

The sample uses Python random seed 74381 and draws 100 distinct test rows without replacement. I reviewed the BGE top question for each, requiring a direct equivalent to ask for the same fact with the same constraints. None qualified. For example, sample 63 asks for a definition while training asks for causes and symptoms, and sample 92 concerns different countries. This screen cannot measure matches outside the top position or evidence exposure. Under independent sampling and perfect labels, zero out of 100 gives an approximate one-sided 95% upper limit of 2.95% for this specific top-one event.

Evidence processing joins labels by file, dataset and row, then groups selected spans in original order per passage. Two zero-length QASPER spans were discarded. keep_refs.csv maps deduplicated excerpts back to source lines and question groups. test_docs.json stores [query index, relevance, document ID, text] ordered with the positive first in each nine-document group. keep_lexical_hits.csv requires a contiguous run inside a selected span and a corresponding original-passage hit. The denominator for coverage is the test document's distinct word grams.

Dense retrieval indexes the joined excerpt for each labelled passage, including titles when labelled. E5 uses the symmetric query prefix and BGE uses CLS. Inputs are capped at 512 tokens. The saved float16 vector array is in KEEP then test order. Search uses the original float32 vectors. For each test passage, the top five excerpts are saved. The joint indicator requires an excerpt in these five linked to one of the test question's 20 nearest training question groups from the same encoder. The question group can represent multiple training rows. Review joint.csv before treating candidates as factual matches.

Paired summaries compare each positive with the mean across the same query's eight distractors. Approximate 95% intervals use the standard error of 24,000 query-level differences assuming independent queries. The intervals are descriptive, especially for sparse events. A tie for maximum splits credit equally. Equal exposure under exchangeability would yield 1/9. Distractors can differ systematically from positives in content, length or relevance. Neither cosine similarity nor the joint indicator establishes contamination or a causal effect on MAP.

Run `python lengths.py` then `python sensitivity.py` after E5 passage retrieval to check two subsets. The first drops queries where any test candidate or its nearest KEEP text exceeded 512 tokens. The second compares against one closest-length distractor within 10% of the positive on that subset.

## Matched control

Download [SQuAD v1.1 train](https://rajpurkar.github.io/SQuAD-explorer/dataset/train-v1.1.json) to `$CHOPPER_DATA/control/train-v1.1.json`. With BGE question and passage outputs available, run

```sh
USE_TF=0 python -u control.py
```

The script verifies the input checksum. Use `--prepare-only` for matching without CUDA. It selects one labelled Wikipedia passage per eligible wiki1hop question, restricting to questions with exactly one such passage. SQuAD uses the sentence containing the first annotated answer, split heuristically at punctuation. The two arms have equal sizes and matched distributions of opening question word category, question length in four-word bins and excerpt length in ten-word bins. Repeated evidence is dropped within each arm. Normalized exact matches to training questions or KEEP excerpts are excluded from SQuAD. Topics, source articles and annotation styles can still differ, and indirect exposure is possible.

The GPU run embeds only the new SQuAD pairs and searches both smaller banks afresh with the same test vectors. Each bank links a question to one excerpt. A hit requires an intersecting pair ID among the top question and evidence neighbors. The primary comparison uses top one on each side, with top 20 by top 5 as a sensitivity check. In results/control_summary.csv, gap_difference is (wiki positive rate minus wiki distractor rate) minus (SQuAD positive rate minus SQuAD distractor rate). CSV values are fractions. The printed values are percentages or percentage points. Normal intervals use paired differences across test queries and condition on the sampled banks. This tests whether the retrieval proxy is unusual for this subset. It does not estimate contamination prevalence or Chopper's performance gain.

## Local LLM adjudication

After `python exposure.py bge`, run `python judge.py --prepare-only` to reconstruct the candidate set, then `USE_TF=0 python -u judge.py`. The latter requires CUDA, Transformers, Accelerate and BF16 support. It downloads the pinned Qwen3-4B-Instruct-2507 weights to the external model cache. Use `--batch 4` if GPU memory is limited. Rerunning resumes from judge_progress.jsonl.

The screen includes 927 unique top-1 joint positives and two separately reported checks missed by that screen. The Norwegian example remains in the 927. Where several rows link the same question group and KEEP excerpt, the first linked row supplies the original question and answer. The judge sees both questions and passages and the training answer, with ranks, scores, and check status withheld. It classifies the languages of the two questions separately. Review judge_review.csv for direct, intermediate, evidence-only, uncertain and invalid results before reporting counts. Language labels and judgments can be wrong. The check cases are selected examples and cannot measure recall. This procedure only assesses selected candidates.

## OpenRouter judge

Use the same 929 input pairs from `python judge.py --prepare-only`. Run `python -u judge_openrouter.py` with requests installed. It reads OPENROUTER_API_KEY from the environment, then from .env using python-dotenv, or prompts for a hidden key. The default concurrency is 15 requests (override with `--workers`). This sends the five text fields of each pair to OpenRouter for openai/gpt-6-luna with low reasoning. Scores, IDs, prior judgments and control labels are withheld. Requests are billable. Use `--dry-run` for offline checks or `--limit 3` on a fresh run for the two controls and Norwegian example. Re-run without the limit to resume. Results live in results/luna_progress.jsonl and results/luna_review.csv. A quote check validates literal presence after whitespace normalization, not factual equivalence. Review the positive decisions and flagged quotes before reporting.
