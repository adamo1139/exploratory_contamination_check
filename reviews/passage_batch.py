"""Read a disjoint slice of pending pairs from a saved adjudication checkpoint.

Run merge_passage_reviews.py before assigning work. Keep pending.csv unchanged
until all reviewers finish their assigned slices. Record decisions by task and
window IDs in separate sol/*.csv files, then merge again.
"""
import argparse
import json
from pathlib import Path

from merge_passage_reviews import BASE, TIERS, records


def batch(base, task, tier, start, count):
    if start < 0 or count <= 0:
        raise ValueError("Invalid range")
    selected = {}
    for row in records(base / "adjudication" / "pending.csv"):
        if (row["task"], row["tier"]) != (task, tier):
            continue
        if start:
            start -= 1
            continue
        selected[int(row["index"])] = row
        if len(selected) == count:
            break
    if not selected:
        return
    folder = base / task / next(iter(selected.values()))["snapshot"]
    for i, pair in enumerate(records(folder / (tier + ".csv"))):
        if i not in selected:
            continue
        row = selected.pop(i)
        if any(row[k] != pair[k] for k in ("eval_window", "train_window")):
            raise ValueError(f"Snapshot changed at {task} {tier} {i}")
        yield dict(**row, eval_text=pair["eval_text"], train_text=pair["train_text"])
        if not selected:
            return
    raise ValueError("Snapshot truncated")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("task")
    parser.add_argument("tier", choices=TIERS)
    parser.add_argument("start", type=int)
    parser.add_argument("count", type=int)
    parser.add_argument("--base", type=Path, default=BASE)
    args = parser.parse_args()
    for pair in batch(**vars(args)):
        print(json.dumps(pair, ensure_ascii=False))
