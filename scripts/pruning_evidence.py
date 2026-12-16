"""Resolve reviewed overlaps to the archived Chopper training coordinates."""

import csv
import gzip
import json
from collections import defaultdict, Counter
from pathlib import Path
import pyarrow as pa
import pyarrow.ipc as ipc
from compare_passage_bodies import variants, tokens
from prepare_passages import normalized

ARCHIVE = Path("data/chopper_archive")
TRAIN = ARCHIVE / "training"
OUT = Path("results/pruning")
WIKI = Path("results/passage_review/wiki_bison/1f7bda6cda98b1ef-1202605")


def records(path):
    with open(path, newline="") as stream:
        yield from csv.DictReader(stream)


def hotpot():
    """Reconstruct the English top 100 and gold union from the scoring cache."""
    cache = (
        Path.home()
        / ".cache/huggingface/datasets/mteb___hotpot_qa_test_top_250_only_w_correct-v2"
    )

    def load(config, rev):
        (path,) = (cache / config / "0.0.0" / rev).glob("*.arrow")
        return ipc.open_stream(pa.memory_map(str(path))).read_all()

    with gzip.open(
        ARCHIVE / "github/examples/hotpotqa_hn/uibk-embedding-v1_top100.json.gz"
    ) as f:
        ranked = json.load(f)
    refs = defaultdict(dict)
    for q, ids in ranked.items():
        assert len(set(ids)) == 100
        for cid in ids:
            refs[cid][q] = "unjudged"
    for r in load("default", "c35ab010ceabeead189cfa05ff5c415512f90289").to_pylist():
        refs[r["corpus-id"]][r["query-id"]] = "positive"
    index = defaultdict(list)
    for doc in load("corpus", "617612fa63afcb60e3b134bed8b7216a99707c37").to_pylist():
        if doc["_id"] in refs:
            text = doc["text"] if doc["text"].strip() else doc["title"]
            norm = normalized(text)
            index[tokens(norm) or norm].append(
                (doc["_id"], text, norm, refs.pop(doc["_id"]))
            )
    assert not refs
    return index


def build():
    OUT.mkdir(exist_ok=True, parents=True)
    flags = defaultdict(set)
    groups, _ = json.loads(Path("results/questions.json").read_text())
    for name in ["docs/wikipedia/combined.csv", "docs/mteb_review/shortlist.csv"]:
        for r in records(name):
            if r.get("retained_pair", "True") == "True":
                q, sources = groups[int(r["train_id"])]
                assert q == r["train_question"]
                for file, line, _, _ in sources:
                    flags[file, line, -1].add("question_or_answer_fact")
    retained = set()
    for tier in ["delta", "medium"]:
        for r in records(WIKI / tier / "review.csv"):
            assert r["review"] in ("SAME", "PARTIAL", "DIFFERENT", "UNCERTAIN")
            if r["review"] in ("SAME", "PARTIAL"):
                retained.add(r["train_window"])
    found = set()
    for r in records(WIKI / "train_refs.csv"):
        if r["chunk"] in retained:
            found.add(r["chunk"])
            flags[r["file"], int(r["line"]), int(r["passage"])].add("wiki_semantic")
    assert found == retained
    for r in records("results/passage_review/body_matches.csv"):
        flags[r["file"], int(r["line"]), int(r["passage"])].add("body_" + r["match"])
    # Link every contribution to a qualifying union, including short sequences.
    union = defaultdict(set)
    hits = []
    for path in sorted(TRAIN.rglob("ctx_*.jsonl")):
        name = str(path.relative_to(TRAIN))
        with open("results/" + path.stem + ".hits.jsonl") as f:
            for record in f:
                j, line, i, shared = json.loads(record)
                union[j].update(shared)
                hits.append((j, (name, line, i)))
    docs = json.loads(Path("results/test_docs.json").read_text())
    matched = set()
    for j, shared in union.items():
        w = tokens(docs[j][3].lower()).split()
        grams = (
            {tuple(w[i : i + 8]) for i in range(len(w) - 7)}
            if len(w) >= 8
            else {tuple(w)}
        )
        assert all(tuple(x.split()) in grams for x in shared), j
        if len(shared) * 2 >= len(grams):
            matched.add(j)
    assert len(matched) == 385, len(matched)
    for j, coord in hits:
        if j in matched:
            flags[coord].add("wiki_lexical")
    print("Input flags", Counter(x for row in flags.values() for x in row), flush=True)
    index = hotpot()
    counts = defaultdict(set)
    cache = {}
    with open(OUT / "hotpot.csv", "w") as stream:
        writer = csv.writer(stream, lineterminator="\n")
        writer.writerow(["file", "line", "passage", "cid", "match"])
        for path in sorted(TRAIN.rglob("ctx_*.jsonl")):
            name = str(path.relative_to(TRAIN))
            print(name, flush=True)
            with path.open() as f:
                for line, record in enumerate(f, 1):
                    for i, p in enumerate(json.loads(record)["passages"]):
                        text = p["text"]
                        if text not in cache:
                            found = {}
                            for _, _, body in variants(text):
                                norm = normalized(body)
                                for cid, orig, clean, links in index.get(
                                    tokens(norm) or norm, ()
                                ):
                                    mode = (
                                        0 if orig == body else 1 if clean == norm else 2
                                    )
                                    if cid in found:
                                        continue
                                    found[cid] = (
                                        "verbatim",
                                        "normalized",
                                        "word_tokens",
                                    )[mode]
                                    for q, role in links.items():
                                        for k in range(mode, 3):
                                            counts[role, k].add(q)
                                            counts["any", k].add(q)
                            cache[text] = found
                        for cid, mode in cache[text].items():
                            flags[name, line, i].add("hotpot_" + mode)
                            writer.writerow([name, line, i, cid, mode])
    totals = {
        s: [len(counts[s, k]) for k in range(3)]
        for s in ("positive", "unjudged", "any")
    }
    print(totals)
    assert totals == dict(
        positive=[581, 604, 620], unjudged=[995, 997, 997], any=[996, 997, 997]
    )
    with open(OUT / "flags.csv", "w") as stream:
        writer = csv.writer(stream, lineterminator="\n")
        writer.writerow(["file", "line", "passage", "evidence"])
        for coord, reasons in sorted(flags.items()):
            writer.writerow([*coord, "|".join(sorted(reasons))])


if __name__ == "__main__":
    build()
