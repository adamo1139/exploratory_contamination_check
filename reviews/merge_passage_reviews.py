"""Reconcile pair-level assessments with a frozen set of passage snapshots."""

import argparse
import csv
from collections import Counter, defaultdict
from pathlib import Path
import json

BASE = Path("results/passage_review/mteb_bison")
LABELS = ("SAME", "PARTIAL", "DIFFERENT", "UNCERTAIN")
TIERS = ("same", "partial_high", "partial_medium")


def records(path):
    with path.open(newline="") as f:
        yield from csv.DictReader(f)


def save(path, rows):
    tmp = path.with_suffix(".tmp")
    with tmp.open("w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=rows[0])
        writer.writeheader()
        writer.writerows(rows)
    tmp.replace(path)


# Draw independently of the verdicts, including earlier sequential reviews.
SEEDS = {"RuBQReranking": 178, "VoyageMMarcoReranking": 179, "AlloprofReranking": 180}


def estimate(stats, output):
    from random import Random

    decisions = {(r["task"], r["tier"], r["index"]): r["review"] for r in output}
    samples = []
    total_est = 0.0
    for row in stats:
        task, tier, n = row["task"], row["tier"], row["total"]
        if not n:
            continue
        indices = range(n)
        if task in SEEDS and tier != "same" and row["PENDING"]:
            indices = Random(SEEDS[task]).sample(range(n), min(100, n))
        counts = Counter(decisions.get((task, tier, i), "PENDING") for i in indices)
        k = len(indices)
        hits = counts["SAME"] + counts["PARTIAL"]
        est = ""
        if not counts["PENDING"]:
            p = hits / k
            total_est += n * p
            est = round(n * p, 2)
        samples.append(
            dict(
                task=task,
                tier=tier,
                population=n,
                sampled=k,
                pending=counts["PENDING"],
                retained=hits,
                uncertain=counts["UNCERTAIN"],
                estimated_retained=est,
            )
        )
    if any(row["PENDING"] for row in stats) and not any(r["pending"] for r in samples):
        print(f"Estimated retained pairs {total_est:,.0f} from stratified sampling")
    return samples


def merge(base):
    dest = base / "adjudication"
    dest.mkdir(exist_ok=True)
    source = dest / "snapshots.json"
    if not source.exists():
        folders = {}
        for path in sorted(base.glob("*/*/status.json")):
            info = json.loads(path.read_text())
            task = info["task"]
            if task in folders:
                raise ValueError(f"Choose one snapshot per task in {source}")
            folders[task] = path.parent.name
        if not folders:
            raise ValueError("No snapshots")
        source.write_text(json.dumps(folders, indent=2))
    snapshots = json.loads(source.read_text())
    decisions = {}
    for path in sorted((base / "sol").glob("*.csv")):
        for row in records(path):
            key = row["task"], row["eval_window"], row["train_window"]
            if (
                key in decisions
                or row["review"] not in LABELS
                or not row["reason"].strip()
            ):
                raise ValueError((path, key))
            decisions[key] = (row["review"], row["reason"], path.stem)
    pending = []
    coverage = []
    stats = []
    output = []
    questions = []
    for task, snap in snapshots.items():
        folder = base / task / snap
        info = json.loads((folder / "status.json").read_text())
        refs = defaultdict(set)
        for r in records(folder / "evaluation_refs.csv"):
            if r["task"] != task:
                raise ValueError(f"Incorrect task in {folder}")
            role = (
                "unjudged"
                if r["score"] == ""
                else "positive" if float(r["score"]) > 0 else "negative"
            )
            refs[r["chunk"]].add((r["lang"], r["qid"], role))
        train = defaultdict(set)
        for r in records(folder / "train_refs.csv"):
            train[r["chunk"]].add((r["file"], r["line"], r["passage"]))
        candidate_roles = defaultdict(set)
        candidate_training = set()
        retained_training = set()
        seen = set()
        by_q = defaultdict(Counter)
        for tier in TIERS:
            counts = Counter()
            for i, r in enumerate(records(folder / (tier + ".csv"))):
                a, b = r["eval_window"], r["train_window"]
                key = task, a, b
                if key in seen or not refs[a] or b not in train:
                    raise ValueError(key)
                seen.add(key)
                candidate_training.update(train[b])
                label, reason, origin = r["review"], r["reason"], "prior"
                if key in decisions:
                    if label != "PENDING":
                        raise ValueError(f"Preexisting review {key}")
                    label, reason, origin = decisions.pop(key)
                if label != "PENDING":
                    if label not in LABELS or not reason.strip():
                        raise ValueError(key)
                    output.append(
                        dict(
                            task=task,
                            snapshot=snap,
                            tier=tier,
                            index=i,
                            eval_window=a,
                            train_window=b,
                            bison=r["choice"],
                            review=label,
                            reason=reason,
                            source=origin,
                        )
                    )
                else:
                    pending.append(
                        dict(
                            task=task,
                            snapshot=snap,
                            tier=tier,
                            index=i,
                            eval_window=a,
                            train_window=b,
                        )
                    )
                if label in ("SAME", "PARTIAL"):
                    retained_training.update(train[b])
                counts[label] += 1
                for lang, qid, role in refs[a]:
                    candidate_roles[lang, qid].add(role)
                    counter = by_q[lang, qid]
                    counter[label] += 1
                    if label in ("SAME", "PARTIAL"):
                        counter[role] += 1
            stats.append(
                dict(
                    task=task,
                    tier=tier,
                    total=sum(counts.values()),
                    **{k: counts[k] for k in (*LABELS, "PENDING")},
                )
            )
        for stage, roles, training in [
            ("candidates", candidate_roles.values(), candidate_training),
            (
                "reviewed_hits",
                [c for c in by_q.values() if c["SAME"] or c["PARTIAL"]],
                retained_training,
            ),
        ]:
            coverage.append(
                dict(
                    task=task,
                    stage=stage,
                    bison_pending=info["total"] - info["done"],
                    review_pending=sum(c["PENDING"] for c in stats[-3:]),
                    queries=len(roles),
                    positive=sum("positive" in r for r in roles),
                    negative=sum("negative" in r for r in roles),
                    both=sum("positive" in r and "negative" in r for r in roles),
                    unjudged=sum("unjudged" in r for r in roles),
                    train_rows=len({(f, line) for f, line, _ in training}),
                    train_passage_occurrences=len(training),
                )
            )
        for (lang, qid), c in sorted(by_q.items()):
            questions.append(
                dict(
                    task=task,
                    language=lang,
                    qid=qid,
                    bison_pairs_pending_global=info["total"] - info["done"],
                    pending_reviews=c["PENDING"],
                    uncertain=c["UNCERTAIN"],
                    same=c["SAME"],
                    partial=c["PARTIAL"],
                    positive=int(bool(c["positive"])),
                    negative=int(bool(c["negative"])),
                    unjudged=int(bool(c["unjudged"])),
                )
            )
        print(
            task,
            len(seen),
            sum(c["PENDING"] for c in stats[-3:]),
            "pending",
            sum(bool(c["SAME"] + c["PARTIAL"]) for c in by_q.values()),
            "queries with reviewed hits",
        )
    if decisions:
        raise ValueError(f"Unknown review {next(iter(decisions))}")
    for name, rows in [("decisions", output), ("pending", pending)]:
        path = dest / (name + ".csv")
        if rows:
            save(path, rows)
        else:
            path.unlink(missing_ok=True)
    samples = estimate(stats, output)
    if samples:
        save(dest / "sample.csv", samples)
    save(dest / "summary.csv", stats)
    save(dest / "coverage.csv", coverage)
    save(dest / "candidate_queries.csv", questions)
    print(
        len(output),
        "reviewed of",
        sum(x["total"] for x in stats),
        Counter(x["review"] for x in output),
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--base", type=Path, default=BASE)
    merge(parser.parse_args().base)
