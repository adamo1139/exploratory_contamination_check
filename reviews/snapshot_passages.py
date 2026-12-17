"""Pull committed Qwen/Bison passage decisions from rigga and build review queues."""

import argparse
from contextlib import redirect_stdout, ExitStack
import csv
import gzip
import json
from pathlib import Path
import shutil
import sqlite3
import subprocess
import sys
import tarfile
import tempfile

TASKS = (
    "RuBQReranking",
    "SyntecReranking",
    "AskUbuntuDupQuestions",
    "AlloprofReranking",
    "VoyageMMarcoReranking",
    "StackOverflowDupQuestions",
    "HotpotQAHardNegatives",
    "HotpotQA-PLHardNegatives",
)
FILES = (
    "review.csv",
    "evaluation_refs.csv",
    "train_refs.csv",
    "boards.csv",
    "queries.csv",
    "status.json",
)
BASE = Path("results/passage_review/mteb_bison")
DATA = Path("/media/nvme_2tb/chopper/data")


def prepare(data, task, out):
    import numpy as np
    import judge_passages as j

    root = data / f"passages_{task}"
    board = root / "boards/qwen8" / f"{task}.complete.npz"
    positives = task == "HotpotQA-PLHardNegatives" and not board.exists()
    if positives:
        root = data / "passages_body"
    path = board if board.exists() else root / "qwen8.npz"
    if not path.exists():
        print(task, "missing rankings", path)
        return False
    with np.load(path) as f:
        key = str(f["key"])
    run = j.j.fingerprint([j.REVISION, j.body("", ""), key])[:16]
    cache = root / "bison" / run / "progress.sqlite"
    if not cache.is_file():
        print(task, "no verdict cache", cache)
        return False
    with sqlite3.connect(":memory:", uri=True) as db:
        with sqlite3.connect(cache.resolve().as_uri() + "?mode=ro", uri=True) as src:
            src.backup(db, pages=1024)
        if not db.execute("SELECT 1 FROM verdicts LIMIT 1").fetchone():
            print(task, "no saved decisions yet")
            return False
        db.execute(
            "ATTACH DATABASE ? AS inv",
            ((root / "inventory.db").resolve().as_uri() + "?mode=ro",),
        )
        rows = np.array(
            [
                chunk - 1
                for chunk, in db.execute(
                    """SELECT DISTINCT l.chunk FROM inv.locations l JOIN inv.evaluation e
               ON e.doc=l.doc WHERE e.task=? ORDER BY l.chunk""",
                    (task,),
                )
            ],
            dtype=np.int64,
        )
        if not len(rows):
            raise ValueError(f"No windows for {task}")
        meta = json.loads((root / "manifest.json").read_text())
        ranks = j.rankings(
            root,
            meta["eval_windows"],
            meta["train_windows"],
            key,
            ("qwen8",),
            task,
            rows,
        )
        total = len(rows) * ranks[0][1].shape[1]
        j.export(out, db, ranks, rows, task)
        with (out / "queries.csv").open() as f:
            pending = int(next(csv.DictReader(f))["pending_global"])
        if pending == total:
            print(task, "no matching saved decisions")
            return False
        status = dict(
            task=task,
            run=run,
            total=total,
            done=total - pending,
            positives_only=positives,
        )
        (out / "status.json").write_text(json.dumps(status))
        return True


def send(tasks):
    with gzip.GzipFile(
        fileobj=sys.stdout.buffer, mode="wb", compresslevel=2
    ) as stream, tarfile.open(fileobj=stream, mode="w|") as archive:
        for task in tasks:
            with tempfile.TemporaryDirectory(dir=DATA) as tmp:
                with redirect_stdout(sys.stderr):
                    print("Reading", task, flush=True)
                    if not prepare(DATA, task, Path(tmp)):
                        continue
                for name in FILES:
                    archive.add(Path(tmp) / name, arcname=f"{task}/{name}")


def queues(folder):
    import next_wikipedia
    import wikipedia_medium

    names = ("same", "partial_high", "partial_medium")
    counts = dict.fromkeys(names, 0)
    with ExitStack() as stack:
        reader = csv.DictReader(
            stack.enter_context((folder / "review.csv").open(newline=""))
        )
        writers = {}
        for name in names:
            stream = stack.enter_context((folder / f"{name}.csv").open("x", newline=""))
            writers[name] = csv.DictWriter(
                stream, fieldnames=[*reader.fieldnames, "review", "reason"]
            )
            writers[name].writeheader()
        for row in reader:
            if row["choice"] == "SAME":
                name = "same"
            elif next_wikipedia.eligible(row):
                name = "partial_high"
            elif wikipedia_medium.medium(row):
                name = "partial_medium"
            else:
                continue
            writers[name].writerow(dict(row, review="PENDING", reason=""))
            counts[name] += 1
    (folder / "counts.json").write_text(json.dumps(counts))
    return counts


def unpack(stream, base, tasks):
    base.mkdir(exist_ok=True, parents=True)
    total = 0
    with tempfile.TemporaryDirectory(dir=base) as tmp, tarfile.open(
        fileobj=stream, mode="r|gz"
    ) as archive:
        for member in archive:
            task, sep, name = member.name.partition("/")
            if not sep or task not in tasks or name not in FILES or not member.isfile():
                raise ValueError(member.name)
            folder = Path(tmp) / task
            folder.mkdir(exist_ok=True)
            with (folder / name).open("xb") as f:
                shutil.copyfileobj(archive.extractfile(member), f)
            if name != "status.json":
                continue
            info = json.loads((folder / name).read_text())
            run = info["run"]
            if (
                info["task"] != task
                or len(run) != 16
                or any(c not in "0123456789abcdef" for c in run)
            ):
                raise ValueError(info)
            if not all((folder / n).is_file() for n in FILES):
                raise ValueError(f"Incomplete transfer for {task}")
            dest = base / task / f"{run}-{int(info['done'])}"
            dest.parent.mkdir(exist_ok=True)
            if dest.exists():
                counts = json.loads((dest / "counts.json").read_text())
            else:
                counts = queues(folder)
                folder.rename(dest)
            total += sum(counts.values())
            scope = " (positives only)" if info["positives_only"] else ""
            print(
                f"{task}{scope} {info['done']:,}/{info['total']:,}",
                counts,
                dest,
                flush=True,
            )
    print(f"Selected {total:,} candidate pairs across task snapshots", flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("host", nargs="?", default="adamo@adamo-rigga")
    parser.add_argument("--only", nargs="+", choices=TASKS)
    parser.add_argument("--send", action="store_true", help=argparse.SUPPRESS)
    args = parser.parse_args()
    tasks = list(dict.fromkeys(args.only or TASKS))
    if args.send:
        send(tasks)
        return
    command = (
        "cd ~/projects/chopper/exploratory_contamination_check && "
        "PYTHONPATH=scripts:. /media/nvme_2tb/chopper/envs/embedding/bin/python - --send --only "
        + " ".join(tasks)
    )
    with Path(__file__).open("rb") as source, subprocess.Popen(
        ["ssh", "-T", args.host, command], stdin=source, stdout=subprocess.PIPE
    ) as proc:
        try:
            unpack(proc.stdout, BASE, tasks)
            proc.stdout.read()
        except (tarfile.TarError, EOFError) as exc:
            raise SystemExit(
                "Snapshot interrupted. See SSH output above and rerun."
            ) from exc
        if proc.wait():
            raise SystemExit(f"SSH export failed ({proc.returncode}). Rerun to retry.")


if __name__ == "__main__":
    main()
