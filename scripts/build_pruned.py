"""Build both RockTheBoat datasets from one frozen source-coordinate manifest."""

import csv
import hashlib
import json
import shutil
from collections import Counter, defaultdict
from contextlib import ExitStack
from pathlib import Path

from pruning_evidence import ARCHIVE, OUT, TRAIN, records

BASE = "chopper_wikimulti_decontaminated_"
RELEASE = Path("results/huggingface")
VARIANTS = ("dropped", "pruned")
VAL = [
    "benchmark_chains/ctx_val.jsonl",
    "benchmark_chains/qw_val.jsonl",
    "final_mix/val/ctx_hs.jsonl",
    "final_mix/val/qw_hs.jsonl",
    "final_mix/val/hs_rows.json",
]


def digest(path):
    with path.open("rb") as f:
        return hashlib.file_digest(f, "sha256").hexdigest()


def key(r):
    return r["dataset"], r["row"]


def prune(c, label, marked):
    ps = c["passages"]
    if -1 in marked:
        return "question", None
    if c["allin"] not in (0, 1):
        return "ambiguous", None
    if len(marked) == len(ps):
        return "empty", None
    if any(i in marked for i, _, _ in label["spans"]):
        return "keep", None
    # Groups refer to source positions. Only span indices address the current list.
    support = {pos for g in c["groups"] for pos in g}
    if any(ps[i].get("group") != -1 or ps[i]["pos"] in support for i in marked):
        return "support", None
    if c["allin"] == 1 and not (
        label["spans"] or any(p.get("group", -1) >= 0 for p in ps)
    ):
        return "ambiguous", None
    kept = [i for i in range(len(ps)) if i not in marked]
    remap = {i: j for j, i in enumerate(kept)}
    updated = dict(c, passages=[ps[i] for i in kept])
    targets = dict(label, spans=[[remap[i], a, b] for i, a, b in label["spans"]])
    return "edit", (updated, targets)


def encode(row):
    return json.dumps(row, ensure_ascii=False) + "\n"


def build():
    source_hash = {
        n.removeprefix("dataset/"): h
        for h, n in (
            s.split(maxsplit=1)
            for s in (ARCHIVE / "dataset.sha256").read_text().splitlines()
        )
    }
    marked = defaultdict(set)
    for r in records(OUT / "flags.csv"):
        marked[r["file"], int(r["line"])].add(int(r["passage"]))
    dirs = {v: RELEASE / (BASE + v) for v in VARIANTS}
    for path in dirs.values():
        path.mkdir(parents=True, exist_ok=True)
        for name in VAL:
            src = ARCHIVE / "dataset" / name
            assert digest(src) == source_hash[name]
            (path / name).parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(src, path / name)
    totals = {}
    with (OUT / "decisions.csv").open("w") as stream:
        writer = csv.writer(stream, lineterminator="\n")
        writer.writerow(["file", "line", "dataset", "row", "decision", "indices"])
        for src in sorted(TRAIN.rglob("ctx_*.jsonl")):
            name = str(src.relative_to(TRAIN))
            target = name.replace("ctx_", "qw_")
            for n in (name, target):
                assert digest(TRAIN / n) == source_hash[n], n
            with (TRAIN / target).open() as f:
                labels = {key(l): l for l in map(json.loads, f)}
            stats = Counter()
            with ExitStack() as stack:
                outputs = {}
                for v, path in dirs.items():
                    (path / name).parent.mkdir(parents=True, exist_ok=True)
                    outputs[v] = [
                        stack.enter_context((path / n).open("w"))
                        for n in (name, target)
                    ]
                for line, raw in enumerate(stack.enter_context(src.open()), 1):
                    c = json.loads(raw)
                    l = labels.pop(key(c))
                    ps = c["passages"]
                    assert all(
                        0 <= i < len(ps) and 0 <= a <= b <= len(ps[i]["text"])
                        for i, a, b in l["spans"]
                    ), (name, line)
                    stats["input"] += 1
                    stats["passages"] += len(ps)
                    bad = marked.pop((name, line), set())
                    assert all(-1 <= i < len(ps) for i in bad)
                    if bad:
                        decision, pair = prune(c, l, bad)
                        stats[decision] += 1
                        writer.writerow(
                            [
                                name,
                                line,
                                *key(c),
                                decision,
                                " ".join(map(str, sorted(bad))),
                            ]
                        )
                        if pair is None:
                            continue
                        c, l = pair
                        stats["excised"] += len(bad)
                        raw = encode(c)
                    else:
                        stats["unchanged"] += 1
                        outputs["dropped"][0].write(raw)
                        outputs["dropped"][1].write(encode(l))
                    outputs["pruned"][0].write(raw)
                    outputs["pruned"][1].write(encode(l))
                    stats["pruned_passages"] += len(c["passages"])
                    if not bad:
                        stats["dropped_passages"] += len(ps)
            assert not labels
            totals[name] = stats
            print(name, stats, flush=True)
    assert not marked and sum(t["input"] for t in totals.values()) == 211577
    (OUT / "stats.json").write_text(json.dumps(totals, indent=2) + "\n")


if __name__ == "__main__":
    build()
