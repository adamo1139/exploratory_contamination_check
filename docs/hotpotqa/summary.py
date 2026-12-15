"""Recompute the HotpotQA table and paired gain comparison from saved scores."""

import csv
from pathlib import Path

import numpy as np

with Path(__file__).with_name('scores.csv').open() as f:
    rows = list(csv.DictReader(f))
assert len(rows) == len({r['qid'] for r in rows}) == 1000


def flag(name):
    return np.array([r[name] == 'True' for r in rows])


passage = flag('positive_match')
union = passage | flag('question_flag')
assert np.array_equal(union, flag('exclude_union'))
scores = np.array([[float(r['uibk']), float(r['chopper'])] for r in rows])
gain = scores[:, 1] - scores[:, 0]
for label, mask in [
    ('All', np.ones(len(rows), bool)),
    ('Drop passages', ~passage),
    ('Drop union', ~union),
    ('Flagged', union),
]:
    print(label, mask.sum(), *(f'{x:.6f}' for x in [*scores[mask].mean(0), gain[mask].mean()]))

rng = np.random.default_rng(42)


def bootstrap(values):
    batches = [
        values[rng.integers(len(values), size=(100, len(values)))].mean(1) for _ in range(100)
    ]
    return np.concatenate(batches)


diff = bootstrap(gain[union]) - bootstrap(gain[~union])
print('Gain difference, flagged minus remaining', gain[union].mean() - gain[~union].mean())
print('95% percentile interval', np.quantile(diff, [0.025, 0.975]))
