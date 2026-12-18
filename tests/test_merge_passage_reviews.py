import json
from random import Random

import pytest

from merge_passage_reviews import merge, records, estimate, TIERS


def test_reconcile(tmp_path):
    task = "Example"
    folder = tmp_path / task / "abc-3"
    folder.mkdir(parents=True)
    (folder / "status.json").write_text(json.dumps(dict(task=task, total=8, done=3)))
    (folder / "evaluation_refs.csv").write_text(
        "task,chunk,lang,qid,score\nExample,1,en,q1,1\nExample,1,en,q2,0\n"
    )
    (folder / "train_refs.csv").write_text(
        "chunk,file,line,passage\n2,a,1,1\n3,a,1,2\n"
    )
    head = "eval_window,train_window,choice,review,reason\n"
    for tier, row in zip(
        TIERS, ["1,2,SAME,PARTIAL,subset\n", "1,3,PARTIAL,PENDING,\n", ""]
    ):
        (folder / f"{tier}.csv").write_text(head + row)
    merge(tmp_path)
    dest = tmp_path / "adjudication"
    assert len(list(records(dest / "pending.csv"))) == 1
    (tmp_path / "sol").mkdir()
    path = tmp_path / "sol" / "test.csv"
    header = "task,eval_window,train_window,review,reason\n"
    decision = "Example,1,3,DIFFERENT,unrelated\n"
    path.write_text(header + decision)
    merge(tmp_path)
    assert not (dest / "pending.csv").exists()
    assert len(list(records(dest / "decisions.csv"))) == 2
    qs = list(records(dest / "candidate_queries.csv"))
    assert [(r["positive"], r["negative"]) for r in qs] == [("1", "0"), ("0", "1")]
    for invalid in [
        decision * 2,
        decision.replace(",3,", ",2,"),
        decision.replace(",3,", ",4,"),
    ]:
        path.write_text(header + invalid)
        with pytest.raises(ValueError):
            merge(tmp_path)


def test_sample_excludes_ordered_prefix():
    task = "RuBQReranking"
    tier = "partial_medium"
    stats = [dict(task=task, tier=tier, total=1000, PENDING=899)]
    indices = Random(178).sample(range(1000), 100)
    output = [dict(task=task, tier=tier, index=i, review="PARTIAL") for i in indices]
    output.append(
        dict(
            task=task,
            tier=tier,
            index=next(i for i in range(1000) if i not in indices),
            review="DIFFERENT",
        )
    )
    assert estimate(stats, output)[0]["estimated_retained"] == 1000
    assert estimate(stats, output[1:])[0]["estimated_retained"] == ""
