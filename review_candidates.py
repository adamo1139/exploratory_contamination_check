"""Build the Wikipedia review set using the frozen compare_judges sample."""

import csv
import json
from collections import defaultdict, Counter
from pathlib import Path
import html
import argparse
import os


def read(path):
    with path.open(newline="") as stream:
        yield from csv.DictReader(stream)


def key(row):
    return row["language"], row["query_id"], row["train_id"]


def render(review, records, annotations):
    labels = {key(r): r for r in read(annotations)}
    if set(labels) != {key(r) for r in records}:
        raise ValueError("Annotations do not match selection")
    for r in records:
        r.update(labels[key(r)])
    with (review / "screened.csv").open("w", newline="") as f:
        writer = csv.DictWriter(f, list(records[0]))
        writer.writeheader()
        writer.writerows(records)

    def escape(s):
        return html.escape(s).replace("|", "&#124;").replace("\n", "<br>")

    groups = defaultdict(list)
    for r in records:
        groups[r["review"]].append(r)
    index = [
        "# WikipediaRerankingMultilingual review",
        "",
        f"{len(records):,} pairs across {len({key(r)[:2] for r in records}):,} evaluation questions. [Full CSV](screened.csv) · [Blind CSV](blind.csv)",
        "",
        "All pairs flagged SAME by either judge are included. The remaining sample uses the comparison answer key. No joint DIFFERENT pairs are included.",
        "",
        "This is a first pass. I screened questions and answers in batches, using shortened training text for most rows. I checked the retained matches and selected difficult cases against their original questions and source material. I had seen some previous verdicts.",
        "",
        "| Review | Pairs | Evaluation questions | Both SAME | Qwen only SAME | Bison only SAME | Neither SAME |",
        "|---|---:|---:|---:|---:|---:|---:|",
    ]
    definitions = {
        "Equivalent": "Same core question and compatible answer after resolving clues. These include indirect matches and differences in precision.",
        "Partial": "Related question, different scope, or incomplete or conflicting evidence.",
        "Reversed": "The questions trade a clue for the requested answer, sometimes covering only part of the fact.",
        "Unresolved": "The source context does not identify the subject clearly enough.",
        "Mismatch": "The screening pass found a different entity, event or requested fact.",
    }
    for label, definition in definitions.items():
        subset = groups[label]
        cell = Counter((r["qwen"] == "SAME", r["bison"] == "SAME") for r in subset)
        index.append(
            f"| [{label}]({label}.md) | {len(subset):,} | {len({key(r)[:2] for r in subset}):,} | {cell[True, True]} | {cell[True, False]} | {cell[False, True]} | {cell[False, False]} |"
        )
        lines = [
            f"# {label} · {len(subset):,} pairs",
            "",
            definition,
            "",
            "[Review index](README.md) · [Evidence and source references](screened.csv)",
            "",
            "| ID · Language · Eval / Train | Evaluation | Training | Qwen / Bison | Review |",
            "|---|---|---|---|---|",
        ]
        for r in subset:
            a = escape(r["test_question"])
            if r["english"] and r["english"] != r["test_question"]:
                a += "<br><br>" + escape(r["english"])
            b = escape(r["train_question"])
            if r["train_answer"]:
                b += (
                    "<br><br>"
                    + escape(r["train_answer"][:160])
                    + ("…" if len(r["train_answer"]) > 160 else "")
                )
            lines.append(
                f"| {r['id']} · {r['language']} · {r['query_id']} / {r['train_id']} | {a} | {b} | {r['qwen']} / {r['bison']} | {escape(r['note'])} |"
            )
        (review / (label + ".md")).write_text("\n".join(lines) + "\n")
    index += [
        "",
        "Question counts can overlap across rows. The CSV includes the original evaluation passage, training answer, retained training spans and source file references. Empty fields mean no corresponding data was available.",
        "",
    ]
    (review / "README.md").write_text("\n".join(index))


def build(out, root, annotations):
    summary = json.loads((out / "summary.json").read_text())
    sample = {
        key(r): r
        for r in read(out / "answer_key.csv")
        if "UNCERTAIN" in (r["qwen"], r["bison"])
        and "SAME" not in (r["qwen"], r["bison"])
    }
    selected = {}
    counts = Counter()
    for r in read(out / "pairs.csv"):
        cell = r["qwen"], r["bison"]
        counts[cell] += 1
        if "SAME" in cell or key(r) in sample:
            if key(r) in selected:
                raise ValueError(f"Duplicate pair {key(r)}")
            if key(r) in sample and cell != (
                sample[key(r)]["qwen"],
                sample[key(r)]["bison"],
            ):
                raise ValueError("Sample labels disagree with pairs.csv")
            selected[key(r)] = r
    matrix = summary["qwen_rows_bison_columns"]
    expected = {(q, b): n for q, row in matrix.items() for b, n in row.items()}
    if counts != Counter(expected) or not sample.keys() <= selected.keys():
        raise ValueError("Incomplete comparison")
    sizes = Counter((r["qwen"], r["bison"]) for r in selected.values())
    for cell, n in counts.items():
        target = (
            n
            if "SAME" in cell
            else min(n, summary["per_cell_limit"])
            if "UNCERTAIN" in cell
            else 0
        )
        if sizes[cell] != target:
            raise ValueError(f"Bad sample size for {cell}")
    train, queries = json.loads((root / "questions.json").read_text())
    lookup = {(lang, k): (i, x) for i, (lang, k, x) in enumerate(queries)}
    docs = defaultdict(list)
    for i, pos, _, p in json.loads((root / "test_docs.json").read_text()):
        if int(pos) == 1:
            docs[i].append(p)
    keep = json.loads((root / "keep.json").read_text())
    refs = defaultdict(dict)
    for ref in read(root / "keep_refs.csv"):
        refs[ref["train_id"]][int(ref["keep_id"])] = None
    review = out / "review"
    review.mkdir(exist_ok=True)
    files = defaultdict(dict)
    answers = defaultdict(dict)
    for tid in {k[2] for k in selected}:
        for path, line, dataset, row in train[int(tid)][1]:
            files[path][line] = (tid, dataset, row)
    source = (
        Path(os.getenv("CHOPPER_DATA", "/media/adamo/usemka/maked/chopper_data"))
        / "chopper_demo"
    )
    for path, wanted in files.items():
        with (source / path).open("rb") as stream:
            for line, raw in enumerate(stream, 1):
                if line in wanted:
                    tid, dataset, row = wanted.pop(line)
                    data = json.loads(raw)
                    if (dataset, row) != (data["dataset"], data["row"]):
                        raise ValueError(f"Stale source {path} line {line}")
                    if data.get("answer"):
                        answers[tid][str(data["answer"])] = None
                    if not wanted:
                        break
        if wanted:
            raise ValueError(f"Missing source rows in {path}")
    records = []
    for (lang, qid, tid), r in sorted(
        selected.items(), key=lambda x: (x[0][0], int(x[0][1][10:]), int(x[0][2]))
    ):
        i, text = lookup[lang, qid]
        question, sources = train[int(tid)]
        if (text, question) != (r["test_question"], r["train_question"]):
            raise ValueError(f"Question mismatch {lang} {qid} {tid}")
        records.append(
            dict(
                id=len(records) + 1,
                **r,
                train_answer=" | ".join(sorted(answers[tid])),
                eval_evidence="\n\n".join(docs[i]),
                train_evidence="\n\n".join(keep[k] for k in refs[tid]),
                sources=json.dumps(sources, ensure_ascii=False),
            )
        )
    for name, fields in [
        ("all", list(records[0])),
        (
            "blind",
            [
                "id",
                "language",
                "test_question",
                "train_question",
                "train_answer",
                "eval_evidence",
                "train_evidence",
            ],
        ),
    ]:
        with (review / (name + ".csv")).open("w", newline="") as f:
            writer = csv.DictWriter(f, fields, extrasaction="ignore")
            writer.writeheader()
            writer.writerows(records)
    if annotations:
        render(review, records, annotations)
    print(len(records), len({key(r)[:2] for r in records}), sizes)
    print(
        "Missing passages",
        {
            k: sum(not r[k] for r in records)
            for k in ("eval_evidence", "train_evidence", "train_answer")
        },
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("comparison", type=Path)
    parser.add_argument("--root", type=Path, default=Path("results"))
    parser.add_argument("--annotations", type=Path)
    args = parser.parse_args()
    build(args.comparison, args.root, args.annotations)
