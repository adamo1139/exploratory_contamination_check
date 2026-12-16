# Reproduce the original Wikipedia pilot

This guide covers the BGE and Luna pilot. See the [Wikipedia overview](wikipedia/README.md) for the later question and passage reviews.

[Run history and reference counts](README.md) · [Examples](../README.md) · [Original review](../matches.md)

Run commands from the repository root in Bash. Sections 1–4 reproduce the strict candidate list locally. Section 5 is a separate paid review. The SQuAD comparison and E5 question comparison are independent of that review.

## 1. Set up the environment

The recorded run used Linux, Python 3.11.8, a GeForce RTX 5080, CUDA-enabled PyTorch 2.9.0 and 32 GB of system RAM. Use a CUDA build of PyTorch compatible with your GPU. These are the package versions observed in the run environment.

```bash
uv venv --python 3.11 .venv
source .venv/bin/activate
uv pip install torch==2.9.0 --index-url https://download.pytorch.org/whl/cu128
uv pip install numpy==1.26.4 pyarrow==20.0.0 faiss-cpu==1.12.0 \
  transformers==4.57.3 huggingface-hub==0.36.2 tokenizers==0.22.2 \
  requests==2.33.1 python-dotenv==1.1.1
python -c 'import torch; assert torch.cuda.is_available(); print(torch.cuda.get_device_name())'
```

Set these variables in each new shell. Choose a data directory with room for the datasets and model weights. The training and test files use about 3.2 GB. The recorded `results/` directory used another 2.2 GB in the repository. Use a fresh checkout for a separate experiment because re-running stages replaces some files and the judge resumes from saved requests.

```bash
export CHOPPER_DATA="$PWD/data"
export HF_HOME="$CHOPPER_DATA/hf"
export USE_TF=0
mkdir -p "$CHOPPER_DATA"
```

## 2. Fetch the exact training splits and test files

The following downloads only the inputs used by the audit. Keep other `ctx_*.jsonl` files outside `$CHOPPER_DATA/chopper_demo`. The loader checks for exactly 15 context files. The split names below come from the [base model recipe](https://github.com/wiiiktor/chopper_demo/blob/1926ace00d4e20b04994b1ac3acf933948e4ef2c/chains/full_recipe.sh).

```bash
python - <<'PY'
import os
from pathlib import Path
from huggingface_hub import snapshot_download

root = Path(os.environ["CHOPPER_DATA"])
splits = {
    "benchmark_chains": "train train2 train3",
    "wikipedia_chains": "wtrain",
    "rerank_set": "rrfull",
    "final_mix/train": "cm8k rrfull20 rrfull20b mqu mhtrain2 mhret hpq w2 qasper msc",
}
files = [f"{folder}/{prefix}_{split}.jsonl"
         for folder, names in splits.items() for split in names.split()
         for prefix in ("ctx", "qw")]
train = root / "chopper_demo"
test = root / "WikipediaRerankingMultilingual"
snapshot_download("wiiiktor/chopper_demo", repo_type="dataset",
                  revision="e9955f283acb389c6f7774621c1c60cca3aa27c2",
                  allow_patterns=files, local_dir=train)
snapshot_download("mteb/WikipediaRerankingMultilingual", repo_type="dataset",
                  revision="803771c366038ed587b21e3d8fe25f8f73134fad",
                  allow_patterns=["*/test*.parquet"], local_dir=test)
assert len(files) == 30 and all((train / f).is_file() for f in files)
assert len(list(test.glob("*/test*.parquet"))) == 64
PY
```

## 3. Build the indexes and search

```bash
python experiments/audit.py
python -u experiments/lexical.py
python -u experiments/evidence.py
python experiments/exposure.py
python -u experiments/semantic.py --bge
python experiments/review.py bge
python experiments/sample.py
python -u experiments/passage_search.py --bge
python experiments/exposure.py bge
```

Both embedding commands need `--bge` to select the CUDA encoder. Omitting it selects the CPU E5 path. BGE-M3 revision `5617a9f61b028005a4858fdac845db406aefb181` downloads under `$CHOPPER_DATA/models`. It uses FP16 inference, no prompt, normalized CLS vectors, batches of 128 and a 512-token cap. Question search uses FAISS on CPU. Passage search uses CUDA dot products on float32 vectors and archives a float16 copy. The lexical scan uses six Linux fork workers and requires no model.

| Stage | Files in `results/` | Check |
|---|---|---|
| Question grouping | `questions.json` | 136,977 training groups, 24,000 queries, zero exact matches |
| Lexical | `lexical.csv`, `lexical_hits.csv` | 188 relevant passages with a hit in the all-stage scan |
| Evidence | `keep.json`, `keep_refs.csv`, `test_docs.json` | 205,331 excerpts, 216,000 test records |
| KEEP lexical | `keep_any_paired.csv`, `keep_half_paired.csv` | 29 relevant passages with a hit within a labelled span |
| Questions | `bge.npy`, `bge_top20.npz`, `bge_nearest.csv` | 20 training neighbors per query |
| Sample | `question_sample.csv` | 100 first neighbors sampled with seed 74381 |
| Passages | `bge_evidence.npy`, `bge_passage_top5.npz` | 5 excerpts per passage |
| Joint search | `bge_joint.csv`, `bge_dense_paired.csv`, `bge_joint_paired.csv` | Broad search gives 9,218 distinct relevant passages |

The first index in `questions.json` contains training groups and the second contains test queries. A training group stores its first raw question and all source references. In `keep_refs.csv`, `line` is one-based and `passage_index` is zero-based. In `test_docs.json`, each group of nine starts with the relevant passage. The archived vector arrays store training data before test data.

## 4. Verify the strict set locally

This check reads the joint CSV directly. Run it before the source preparation step, which contains assertions for the original 927 matches and two check cases. Minor numerical differences in tied rankings or changes in input order can affect which rows pass.

```bash
python - <<'PY'
import csv
from collections import Counter
hits = set()
with open("results/bge_joint.csv") as f:
    for r in csv.DictReader(f):
        if r["question_rank"] == r["passage_rank"] == "1":
            hits.add((r["language"], r["query"], r["doc"], r["positive"]))
counts = Counter(x[3] for x in hits)
print(counts)
assert counts == {"1": 927, "0": 2885}
PY
python experiments/judge.py --prepare-only
python scripts/judge_openrouter.py --dry-run
```

The first command counts unique passage records. The next prepares `results/judge_input.jsonl` without loading a model. The last reports 929 pending requests on a fresh run, or fewer if a matching progress file exists. Neither preparation nor dry run sends data.

To trace the [Hoover Dam example](../matches.md#pair-4), find `no/test_query1240` in the input. Its training group is 25298, KEEP ID 14162 and TriviaQA row 44748. The passage comes from line 16309 of `benchmark_chains/ctx_train3.jsonl`. Each source file uses its own line numbering.

## 5. Repeat the paid Luna review

This step submits the original test question and passage, training question, training answer and KEEP excerpt to OpenRouter. Set `OPENROUTER_API_KEY` in your environment or a local, ignored `.env` file. The script also accepts a hidden terminal prompt. The model, schema and prompt are defined in [scripts/judge_openrouter.py](../scripts/judge_openrouter.py).

```bash
python -u scripts/judge_openrouter.py --limit 3
python -u scripts/judge_openrouter.py --workers 15
```

On a fresh run, the first command processes the Italian, Dutch and Norwegian checks. The recorded labels were direct, intermediate and direct respectively. The second command resumes from `results/luna_progress.jsonl` and exports `results/luna_review.csv`. The original batch used parallel curl requests with the same request bodies because Python could not resolve the API host in that environment. Use the Python command where OpenRouter is reachable.

To select the report rows and check their counts without resubmitting requests, run the following.

```bash
python - <<'PY'
import csv
from collections import Counter
with open("results/luna_review.csv") as f:
    rows = list(csv.DictReader(f))
strict = [r for r in rows if r["scope"] == "strict"]
assert len(strict) == 927 and len(rows) == 929
labels = {"direct", "intermediate", "evidence_only"}
pairs = [r for r in rows if r["label"] in labels]
print(Counter((r["scope"], r["cross_language"], r["label"]) for r in pairs))
print("Quotes needing review", sum(r["quote_check"] != "ok" for r in rows))
PY
```

The recorded selection was 58 cross-language pairs, 8 English pairs and 2 additional checks. Review the questions and both excerpts side by side. Check whether each question requests the same relation and answer, whether the training question requires the test fact as an intermediate step, or whether the fact only appears incidentally. Preserve disagreements with the judge as separate notes.

The API model can change and a repeat may return different labels. The scripts stop at CSV export. The [published Markdown](../matches.md) was assembled separately from those rows, with English translations, original texts and review notes. To repeat that editorial step, translate the non-English fields individually, including training answers and excerpts even when the training question is English. Check numbers and names against the originals.

## 6. Repeat the matched SQuAD comparison

This uses the BGE caches from section 3. It does not use Luna labels. The script verifies the downloaded file’s SHA-256 hash and pairs the two sets using seed 74381.

```bash
mkdir -p "$CHOPPER_DATA/control"
curl -fL https://rajpurkar.github.io/SQuAD-explorer/dataset/train-v1.1.json \
  -o "$CHOPPER_DATA/control/train-v1.1.json"
python experiments/control.py --prepare-only
python -u experiments/control.py
```

Expect 8,088 pairs in `results/control_pairs.json`. The CUDA run saves `control_neighbors.npz` and `control_summary.csv`. Compare the two `all` rows with the [recorded results](README.md#matched-squad-comparison). CSV rates are fractions. Terminal rates are percentages.

## Historical E5 question comparison

This optional branch documents the original CPU-only ONNX question run. Skip it for the BGE and Luna workflow. It requires the AVX-512 VNNI model and ONNX Runtime. No completed E5 passage run is required.

```bash
uv pip install onnxruntime==1.23.2
python - <<'PY'
from huggingface_hub import hf_hub_download
from pathlib import Path
import os, shutil
dst = Path(os.environ["CHOPPER_DATA"]) / "e5-small"
dst.mkdir(exist_ok=True)
for name in ["model_qint8_avx512_vnni.onnx", "config.json", "tokenizer.json",
             "tokenizer_config.json", "special_tokens_map.json"]:
    f = hf_hub_download("intfloat/multilingual-e5-small", "onnx/" + name,
                        revision="614241f622f53c4eeff9890bdc4f31cfecc418b3")
    shutil.copyfile(f, dst / name)
PY
OPENBLAS_NUM_THREADS=5 python -u experiments/semantic.py
OPENBLAS_NUM_THREADS=5 python experiments/review.py
python experiments/compare.py
python experiments/lengths.py
```

E5 prefixes both sides with `query: ` and uses normalized masked mean pooling. The comparison writes `results/comparison.csv`. The length check writes `results/e5_lengths.npy` and measures inputs before truncation.
