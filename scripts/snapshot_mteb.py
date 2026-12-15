"""Copy an online Bison snapshot from rigga and export flags for completed boards."""

import argparse
import csv
import json
import sqlite3
import subprocess
import sys
import tarfile
import tempfile
from collections import Counter, defaultdict
from pathlib import Path

import judge_bison as b
import judge_pairs as j
from compare_judges import read
from prepare_mteb import digest, TRAIN_INPUT

FILES = ("manifest.json", "questions.json", "qwen8_top20.npz", "kalm12_top20.npz")


def send(root):
    # Finish the online backup before writing to the network.
    path = b.directory(root) / "progress.sqlite"
    with tempfile.TemporaryDirectory() as tmp:
        copy = Path(tmp) / "progress.sqlite"
        with sqlite3.connect(path.resolve().as_uri() + "?mode=ro", uri=True) as src:
            with sqlite3.connect(copy) as dest:
                src.backup(dest, pages=128)
        with tarfile.open(fileobj=sys.stdout.buffer, mode="w|gz") as archive:
            for name in FILES:
                archive.add(root / name, arcname=name)
            archive.add(copy, arcname=copy.name)


def export(root):
    spec = json.loads((root / "manifest.json").read_text())
    if (
        spec["original"] != TRAIN_INPUT
        or digest(root / "questions.json") != spec["sha256"]
    ):
        raise ValueError("Snapshot does not match the audit manifest")
    done = read(root / "progress.sqlite")
    if not done:
        raise ValueError("No saved judgments")
    counts = defaultdict(Counter)
    flags = defaultdict(list)
    seen = set()
    for key, row in j.pairs(root, b.MODEL, b.body):
        task = row["query_id"].split("/", 1)[0]
        counts[task]["total"] += 1
        if key not in done:
            continue
        seen.add(key)
        result = json.loads(done[key])
        choice = result["choice"]
        counts[task]["done"] += 1
        counts[task][choice] += 1
        if choice in ("SAME", "UNCERTAIN"):
            flags[task].append(
                dict(
                    row,
                    task=task,
                    verdict=choice,
                    **{"p_" + label: v for label, v in result["probabilities"].items()},
                )
            )
    if seen != done.keys() or set(counts) != set(spec["boards"]):
        raise ValueError("Unexpected Bison keys or boards")
    fields = [
        "task",
        "language",
        "query_id",
        "train_id",
        "test_question",
        "train_question",
        "qwen8_rank",
        "qwen8_score",
        "kalm12_rank",
        "kalm12_score",
        "verdict",
        "p_SAME",
        "p_DIFFERENT",
        "p_UNCERTAIN",
    ]
    with (root / "review.csv").open("w", newline="") as stream:
        writer = csv.DictWriter(stream, fields)
        writer.writeheader()
        for task, c in counts.items():
            complete = c["done"] == c["total"]
            print(
                task,
                f"{c['done']}/{c['total']}",
                "SAME",
                c["SAME"],
                "UNCERTAIN",
                c["UNCERTAIN"],
                "exported" if complete else "pending",
            )
            if complete:
                writer.writerows(sorted(flags[task], key=lambda r: -r["p_SAME"]))
    (root / "status.json").write_text(json.dumps(counts, indent=2))
    return len(done)


def pull(host):
    base = Path("results/mteb_snapshots")
    base.mkdir(parents=True, exist_ok=True)
    command = (
        "cd ~/projects/chopper/exploratory_contamination_check && "
        "PYTHONPATH=scripts:$PYTHONPATH /media/nvme_2tb/chopper/envs/embedding/bin/python - --send"
    )
    with tempfile.TemporaryDirectory(dir=base) as tmp:
        root = Path(tmp)
        with (root / "snapshot.tar.gz").open("wb") as stream:
            subprocess.run(
                ["ssh", "-T", host, command],
                input=Path(__file__).read_bytes(),
                stdout=stream,
                check=True,
            )
        with tarfile.open(root / "snapshot.tar.gz", "r:gz") as archive:
            for name in (*FILES, "progress.sqlite"):
                member = archive.getmember(name)
                if not member.isfile():
                    raise ValueError(name)
                (root / name).write_bytes(archive.extractfile(member).read())
        (root / "snapshot.tar.gz").unlink()
        n = export(root)
        target = base / str(n)
        if not target.exists():
            root.rename(target)
        print("Snapshot:", target / "review.csv")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("host", nargs="?", default="adamo@adamo-rigga")
    parser.add_argument("--send", action="store_true", help=argparse.SUPPRESS)
    args = parser.parse_args()
    if args.send:
        send(Path("results/mteb"))
    else:
        pull(args.host)
