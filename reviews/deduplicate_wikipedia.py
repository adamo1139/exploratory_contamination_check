"""Reconcile the published Luna candidates with the two Wikipedia review passes."""

import csv
import json
import re
from pathlib import Path

from review_candidates import read, key

FOLDER = Path("docs/wikipedia")


def unique(rows):
    records = {}
    for row in rows:
        k = key(row)
        if k in records:
            raise ValueError(f"Duplicate pair within input: {k}")
        records[k] = row
    return records


def luna_rows():
    # The published report identifies each training example by source file and line.
    sections = re.split(r'<a id="pair-(\d+)"></a>', Path("matches.md").read_text())
    index = {}
    for number, body in zip(sections[1::2], sections[2::2]):
        query = re.search(r"`(\w+)/(test_query\d+)`", body).groups()
        source = re.search(r"`([^`]+\.jsonl)` line (\d+)", body).groups()
        note = re.search(r"\*\*Review · (.*?)\*\*", body)
        index[query + source] = number, note[1] if note else ""
    if len(index) != len(sections) // 2:
        raise ValueError("Repeated Luna source")
    train, _ = json.loads(Path("results/questions.json").read_text())
    for row in read(Path("results/luna_review.csv")):
        if row["label"] not in {"direct", "intermediate", "evidence_only"}:
            continue
        row["query_id"] = row["query"]
        lang, qid, tid = key(row)
        question, refs = train[int(tid)]
        source = row["file"], row["line"]
        if question != row["train_question"] or source not in {
            (f, str(n)) for f, n, *_ in refs
        }:
            raise ValueError(f"Training ID mismatch for {tid}")
        row["luna_pair"], row["luna_note"] = index.pop((lang, qid) + source)
        yield row
    if index:
        raise ValueError("Missing published Luna candidates")


def main():
    luna = unique(luna_rows())
    screen = unique(read(FOLDER.parent / "wikipedia_screen.csv"))
    facts = unique(read(FOLDER / "facts.csv"))
    retained = unique(read(FOLDER / "equivalent.csv"))
    for k, row in facts.items():
        if row["fact_review"] in {"QA", "Passage"}:
            if k in retained:
                raise ValueError(f"Duplicate across review passes: {k}")
            retained[k] = row
    queries = {k[:2] for k in retained}
    all_keys = retained.keys() | luna.keys()
    print("Before follow-up, shared pairs", len(retained.keys() & luna.keys()))
    print("Before follow-up, shared queries", len(queries & {k[:2] for k in luna}))
    print(
        "Union",
        len(all_keys),
        "pairs across",
        len({k[:2] for k in all_keys}),
        "questions",
    )
    review = unique(read(FOLDER / "luna_review.csv"))
    if review.keys() != luna.keys() - screen.keys():
        raise ValueError(
            "Expected one decision for each Luna pair outside the first pass"
        )
    report = [
        "# Follow-up review of Luna candidates",
        "",
        "These pairs were outside the original 4,462-pair screen. Each number links to the original questions, translations, answers and evidence. The earlier Luna labels are preserved in [combined.csv](combined.csv).",
        "",
        "QA and Passage count toward the total. QA means the training question or answer gives a core answer fact. Passage means the retained training excerpt supplies a key detail. Partial covers incomplete or differently scoped facts. Unsupported means the requested fact is absent.",
        "",
        "| Luna pair | Evaluation question in English | Decision | Reason |",
        "|---|---|---|---|",
    ]
    headings = dict(
        re.findall(
            r'<a id="pair-(\d+)"></a>\s+### \d+ · (.+)', Path("matches.md").read_text()
        )
    )
    for k, annotation in review.items():
        number = annotation["luna_pair"]
        label = annotation["decision"]
        if (
            number != luna[k]["luna_pair"]
            or label not in {"QA", "Passage", "Partial", "Unsupported"}
            or not annotation["reason"]
        ):
            raise ValueError(f"Invalid Luna review for {k}")
        if label in {"QA", "Passage"}:
            retained[k] = luna[k]
        report.append(
            f"| [{number}](../../matches.md#pair-{number}) | {headings[number]} | {label} | {annotation['reason']} |"
        )
    (FOLDER / "luna_review.md").write_text("\n".join(report) + "\n")
    queries = {k[:2] for k in retained}
    print("Final matches", len(retained), "pairs across", len(queries), "questions")
    rows = []
    for k in sorted(all_keys):
        old = luna.get(k, {})
        current = retained.get(k, {})
        source = current or old
        if (
            current
            and old
            and any(current[f] != old[f] for f in ("test_question", "train_question"))
        ):
            raise ValueError(f"Conflicting text for {k}")
        rows.append(
            dict(
                language=k[0],
                query_id=k[1],
                train_id=k[2],
                retained_pair=k in retained,
                retained_query=k[:2] in queries,
                luna_pair=old.get("luna_pair", ""),
                luna_label=old.get("label", ""),
                luna_note=old.get("luna_note", ""),
                luna_followup=review.get(k, {}).get("decision", ""),
                luna_reason=review.get(k, {}).get("reason", ""),
                first_pass=screen.get(k, {}).get("review", ""),
                second_pass=facts.get(k, {}).get("fact_review", ""),
                test_question=source["test_question"],
                train_question=source["train_question"],
            )
        )
    with (FOLDER / "combined.csv").open("w", newline="") as stream:
        writer = csv.DictWriter(
            stream, fieldnames=list(rows[0]), quoting=csv.QUOTE_ALL, lineterminator="\n"
        )
        writer.writeheader()
        writer.writerows(rows)


if __name__ == "__main__":
    main()
