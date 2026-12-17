import csv
import io
import json
import sqlite3
import tarfile

import numpy as np
import judge_passages as j
import prepare_passages as p
import snapshot_passages as s


def test_partial_snapshot(tmp_path):
    task = s.TASKS[0]
    root = tmp_path / f"passages_{task}"
    board = root / "boards/qwen8"
    board.mkdir(parents=True)
    (root / "manifest.json").write_text(
        json.dumps(dict(eval_windows=2, train_windows=5))
    )
    np.savez(
        board / f"{task}.complete.npz",
        key="test",
        rows=[0, 1],
        revision=j.MODELS["qwen8"][1],
        scores=np.ones((2, 5)),
        ids=[[3, 4, 5, 6, 7]] * 2,
    )
    with sqlite3.connect(root / "inventory.db") as db:
        p.schema(db)
        bank = p.Inventory(db, "eval")
        for score in [1, 0]:
            doc = bank.add(f"passage {score}")
            db.execute(
                "INSERT INTO evaluation VALUES(?,?,?,?,?,?)",
                (doc, task, "ru", "q", str(score), score),
            )
        bank = p.Inventory(db, "train")
        for k in range(5):
            bank.add(f"train {k}")
    run = j.j.fingerprint([j.REVISION, j.body("", ""), "test"])[:16]
    cache = root / "bison" / run
    cache.mkdir(parents=True)
    with sqlite3.connect(cache / "progress.sqlite") as db:
        db.execute("CREATE TABLE verdicts(key TEXT PRIMARY KEY,label TEXT)")
        for i, (choice, prob) in enumerate(
            [
                ("SAME", 0),
                ("PARTIAL", 0.8),
                ("PARTIAL", 0.5),
                ("PARTIAL", 0.49),
                ("UNCERTAIN", 0.1),
            ]
        ):
            db.execute(
                "INSERT INTO verdicts VALUES(?,?)",
                (
                    f"1/{3+i}",
                    json.dumps(
                        dict(choice=choice, probabilities=dict(SAME=0.2, PARTIAL=prob))
                    ),
                ),
            )
    out = tmp_path / "export"
    out.mkdir()
    assert s.prepare(tmp_path, task, out)
    buf = io.BytesIO()
    with tarfile.open(fileobj=buf, mode="w:gz") as tar:
        for name in s.FILES:
            tar.add(out / name, arcname=f"{task}/{name}")
    dest = tmp_path / "review" / task / f"{run}-5"
    buf.seek(0)
    s.unpack(buf, tmp_path / "review", [task])
    assert json.loads((dest / "status.json").read_text())["total"] == 10
    for name in ["same", "partial_high", "partial_medium"]:
        with (dest / f"{name}.csv").open() as f:
            assert len(list(csv.DictReader(f))) == 1
    (dest / "same.csv").write_text("preserved")
    buf.seek(0)
    s.unpack(buf, tmp_path / "review", [task])
    assert (dest / "same.csv").read_text() == "preserved"
