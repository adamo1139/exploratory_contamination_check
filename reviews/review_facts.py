"""Join the Wikipedia factual review to review_candidates.py's screened.csv."""

import argparse
import csv
from html import escape
from pathlib import Path

from review_candidates import key, read

LABELS = {
    "QA": "The training question and answer supply a core answer fact, sometimes through a reversed clue.",
    "Passage": "A retained training passage supplies a key detail missing from the question and answer.",
    "Partial": "The overlap is incomplete, qualified differently or requires further inference.",
    "Unsupported": "The training item gives a different fact or conflicts with the evaluation passage.",
    "Unresolved": "The available excerpts are insufficient to decide.",
}


def cell(text):
    return escape(text).replace("|", "&#124;").replace("\n", "<br>")


def queries(rows):
    return {key(row)[:2] for row in rows}


def report(folder, annotations):
    screened = list(read(folder / "screened.csv"))
    prior = [r for r in screened if r["review"] == "Equivalent"]
    rows = [r for r in screened if r["review"] in {"Partial", "Reversed"}]
    notes = list(read(annotations))
    lookup = {key(r): r for r in notes}
    if (
        len(notes) != len(lookup)
        or len(rows) != len(notes)
        or set(lookup) != {key(r) for r in rows}
    ):
        raise ValueError("Expected one annotation per partial or reversed pair")
    for row in rows:
        row.update(lookup[key(row)])
        if row["fact_review"] not in LABELS or not row["reason"]:
            raise ValueError(key(row))
    hits = [r for r in rows if r["fact_review"] in {"QA", "Passage"}]
    lines = [
        "# WikipediaRerankingMultilingual factual overlap",
        "",
        f"Second pass on {len(rows)} pairs across {len(queries(rows))} evaluation questions marked Partial or Reversed in the [first pass](README.md). [Full passages, source references and judge labels](facts.csv).",
        "",
        "I compared the questions, answers and evidence excerpts, expanding selected longer passages. I counted a core answer fact even when the training question asks for a different detail. The notes describe the supplied texts. They do not independently verify their accuracy.",
        "",
        "| Category | Pairs | Distinct evaluation questions |",
        "|---|---:|---:|",
    ]
    groups = {label: [r for r in rows if r["fact_review"] == label] for label in LABELS}
    for label, group in groups.items():
        lines.append(
            f"| [{label}](#{label.lower()}) | {len(group)} | {len(queries(group))} |"
        )
    lines.extend(
        [
            "",
            f"QA and Passage together cover **{len(hits)} pairs and {len(queries(hits))} questions**. Of these questions, {len(queries(hits) - queries(prior))} are additional to the {len(queries(prior))} first-pass equivalent questions. Together the two passes cover {len(hits + prior)} pairs and {len(queries(hits + prior))} questions.",
            "",
            "Questions are counted once per language and evaluation ID. Categories can share questions. English renderings accompany the retained non-English evaluation questions. Training text is shown in its original language.",
            "",
        ]
    )
    print("\n".join(lines))
    for label, group in groups.items():
        lines.extend(
            [
                f"## {label}",
                "",
                LABELS[label],
                "",
                "| ID · Language | Evaluation | Training question and answer | Reason |",
                "|---|---|---|---|",
            ]
        )
        for row in group:
            evaluation = cell(row["test_question"])
            if row["eval_english"]:
                evaluation += "<br><br>" + cell(row["eval_english"])
            train = cell(row["train_question"])
            if row["train_answer"]:
                train += "<br><br>" + cell(row["train_answer"])
            lines.append(
                f"| {row['id']} · {row['language']} | {evaluation} | {train} | {cell(row['reason'])} |"
            )
        lines.append("")
    with (folder / "facts.csv").open("w", newline="") as stream:
        writer = csv.DictWriter(stream, list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    (folder / "facts.md").write_text("\n".join(lines))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    parser.add_argument(
        "--annotations", type=Path, default=Path("docs/wikipedia_facts.csv")
    )
    args = parser.parse_args()
    report(args.folder, args.annotations)
