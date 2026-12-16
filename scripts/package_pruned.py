"""Generate dataset cards, training counts and manifests for both exports."""

import gzip
import json
from collections import Counter
from build_pruned import ARCHIVE, OUT, RELEASE, BASE, VARIANTS, digest

REV = "e9955f283acb389c6f7774621c1c60cca3aa27c2"
AUDIT = "https://github.com/adamo1139/exploratory_contamination_check"
SOURCE = f"https://huggingface.co/datasets/wiiiktor/chopper_demo/tree/{REV}"


def package():
    stats = {
        k: Counter(v) for k, v in json.loads((OUT / "stats.json").read_text()).items()
    }
    total = sum(stats.values(), Counter())
    stages = [
        sum((v for k, v in stats.items() if k.startswith(prefix)), Counter())
        for prefix in [
            ("benchmark_chains/", "wikipedia_chains/"),
            "rerank_set/",
            "final_mix/",
        ]
    ]
    table = "| Training stage | Original | Dropped | Pruned |\n|---|---:|---:|---:|\n"
    for title, t in zip(
        ["Benchmark and Wikipedia chains", "Rerank set", "Final mix", "**Total**"],
        stages + [total],
    ):
        table += f"| {title} | {t['input']:,} | {t['unchanged']:,} | {t['unchanged'] + t['edit']:,} |\n"
    text = f"""Both variants use the same frozen list of training rows and passage indices from the [published Chopper data]({SOURCE}). WikipediaRerankingMultilingual is the only benchmark with a complete semantic passage review. The filters also include reviewed question and answer-fact matches from all ten tasks, exact and normalized passage checks including punctuation-insensitive word matches, Wikipedia lexical overlap, and English HotpotQA candidates from the released UIBK top 100.

{table}
**Dropped** excludes every row touched by any selected match. **Pruned** also drops rows with a question or answer-fact match, required support, a marked KEEP span, ambiguous supervision or no remaining passages. Otherwise it removes the flagged negatives, preserves passage order and remaps KEEP indices. It keeps **{total["edit"]:,} additional rows** by removing **{total["excised"]:,} passages** from those rows.

The names describe the main evaluation target. Filtering is partial. Retrieval and AI review can miss genuine overlap or flag unrelated material. The review counts overlapping factual claims in passage windows, including translations and paraphrases, with a threshold of 20% relative to the window with more claims. The current filters do not cover every benchmark's distractors or establish absence of other overlap."""
    (OUT / "description.md").write_text(text + "\n")
    for v in VARIANTS:
        dest = RELEASE / (BASE + v)
        count = total["unchanged"] + (total["edit"] if v == "pruned" else 0)
        card = f"""---
license: cc-by-sa-4.0
task_categories:
- question-answering
- token-classification
tags:
- chopper
- reranking
- decontamination
---
# Chopper training data · {v}

This RockTheBoat derivative contains **{count:,} training rows** and **{total[v + "_passages"]:,} training passages** for the three-stage Chopper 0.31B recipe. It is an independent dataset release. No retrained weights are included.

{text}

## Use

Use `huggingface_hub.snapshot_download("RockTheBoat/{BASE + v}", repo_type="dataset")` to obtain the original paired JSONL layout. Run the [upstream recipe](https://github.com/wiiiktor/chopper_demo/blob/0f7880fd82efdb219fff69ae5fb2d3008be16e71/chains/full_recipe.sh) with `D` pointing to the downloaded directory. Use a fresh output directory for each run. The optional fourth Polish training stage is outside this release.

Join each ctx file to its qw file by dataset and row within that split. Passage indices in spans are zero-based. The pos field is a source identifier. The original val and hs validation inputs are unchanged and excluded from training counts. This release omits the original retrieval pools and other auxiliary files.

[Audit and methodology]({AUDIT}) · [Original dataset and attribution]({SOURCE}) · [Filtering details and source checksums]({AUDIT}/blob/main/docs/datasets.md) · [Output checksums](manifest.json)

## Attribution

Adapted from wiiiktor/chopper_demo at revision `{REV}`. The [upstream dataset card](https://huggingface.co/datasets/wiiiktor/chopper_demo/blob/{REV}/README.md) documents how the data and teacher labels were produced. This derivative retains the collection license [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

"""
        notices = (
            (ARCHIVE / "training/README.md")
            .read_text()
            .split("## Licenses\n")[1]
            .strip()
        )
        (dest / "README.md").write_text(
            card + "### Upstream notices\n\n" + notices + "\n"
        )
        for filename in ["flags.csv", "decisions.csv"]:
            (dest / (filename + ".gz")).write_bytes(
                gzip.compress((OUT / filename).read_bytes(), compresslevel=5, mtime=0)
            )
        files = {
            str(f.relative_to(dest)): digest(f)
            for f in sorted(dest.rglob("*"))
            if f.is_file() and f.name != "manifest.json" and ".cache" not in f.parts
        }
        manifest = dict(
            variant=v,
            source="wiiiktor/chopper_demo",
            revision=REV,
            training_rows=count,
            training_passages=total[v + "_passages"],
            audit_summary=stats,
            sha256=files,
        )
        (dest / "manifest.json").write_text(json.dumps(manifest, indent=2) + "\n")
        print(dest, count, total[v + "_passages"])


if __name__ == "__main__":
    package()
