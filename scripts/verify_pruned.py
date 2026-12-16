"""Independently verify the exported rows, drop lists, labels and training window references."""

from collections import defaultdict, Counter
from contextlib import ExitStack
import hashlib
import json
import orjson
from build_pruned import (
    ARCHIVE,
    OUT,
    TRAIN,
    BASE,
    RELEASE,
    VAL,
    VARIANTS,
    digest,
    key,
    records,
)
from pruning_evidence import WIKI


def verify():
    bad = defaultdict(set)
    for r in records(OUT / "flags.csv"):
        bad[r["file"], int(r["line"])].add(int(r["passage"]))
    text = {
        r["train_window"]: r["train_text"].encode()
        for t in ["delta", "medium"]
        for r in records(WIKI / t / "review.csv")
        if r["review"] in ("SAME", "PARTIAL")
    }
    lookup = defaultdict(list)
    for r in records(WIKI / "train_refs.csv"):
        if r["chunk"] in text:
            lookup[r["file"], int(r["line"])].append(
                (int(r["passage"]), int(r["byte_start"]), r["chunk"])
            )
    groups, _ = orjson.loads((OUT.parent / "questions.json").read_bytes())
    grouped = {
        (file, line): (ds, row) for _, refs in groups for file, line, ds, row in refs
    }
    del groups
    counts = Counter()
    marked_text = set()
    kept_text = set()
    targets = {v: RELEASE / (BASE + v) for v in VARIANTS}
    for path in targets.values():
        for name in VAL:
            assert digest(path / name) == digest(ARCHIVE / "dataset" / name)
    decisions = {
        (r["file"], int(r["line"])): r["decision"]
        for r in records(OUT / "decisions.csv")
    }
    assert decisions.keys() == bad.keys()
    for f in sorted(TRAIN.rglob("ctx_*.jsonl")):
        name = str(f.relative_to(TRAIN))
        label = name.replace("ctx_", "qw_")
        with (TRAIN / label).open("rb") as stream:
            labels = {key(r): r for r in map(orjson.loads, stream)}
        with ExitStack() as stack:
            outputs = {
                v: [stack.enter_context((folder / n).open("rb")) for n in (name, label)]
                for v, folder in targets.items()
            }
            for line, raw in enumerate(stack.enter_context(f.open("rb")), 1):
                c = json.loads(raw) if b'"allin": NaN' in raw else orjson.loads(raw)
                assert grouped.pop((name, line)) == key(c)
                l = labels.pop(key(c))
                ps = c["passages"]
                for i, start, k in lookup.pop((name, line), []):
                    assert ps[i]["text"].encode()[start:].startswith(text[k]), (
                        name,
                        line,
                        i,
                        k,
                    )
                indices = bad.pop((name, line), set())
                for i in indices - {-1}:
                    marked_text.add(hashlib.sha256(ps[i]["text"].encode()).digest())
                if indices and decisions[name, line] != "edit":
                    continue
                left = [i for i in range(len(ps)) if i not in indices]
                assert left and -1 not in indices
                for i in indices:
                    assert ps[i]["group"] == -1 and all(
                        ps[i]["pos"] not in g for g in c["groups"]
                    )
                kept_text.update(
                    hashlib.sha256(ps[i]["text"].encode()).digest() for i in left
                )
                for v, streams in outputs.items():
                    if v == "dropped" and indices:
                        continue
                    a, b = [orjson.loads(next(stream)) for stream in streams]
                    assert a == dict(c, passages=[ps[i] for i in left])
                    assert l == dict(
                        b, spans=[[left[i], s, e] for i, s, e in b["spans"]]
                    )
                    for i, s, e in b["spans"]:
                        assert 0 <= i < len(left) and 0 <= s <= e <= len(
                            a["passages"][i]["text"]
                        )
                    counts[v] += 1
                    counts[v + "_answer"] += a["allin"] == 1
            assert not labels
            assert all(not f.read(1) for pair in outputs.values() for f in pair)
        print(name, counts, flush=True)
    assert not lookup and not grouped and not bad
    print("Identical flagged texts retained", len(kept_text & marked_text))
    assert not kept_text & marked_text


if __name__ == "__main__":
    verify()
