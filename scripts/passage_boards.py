"""Search additional evaluation windows by benchmark, keeping the combined inventory."""

import csv
import json
import sqlite3

import numpy as np


def report(db, folder, task, scores, ids):
    # A passage can belong to multiple queries and have different labels for each.
    best = {}
    for lang, q, cid, label, chunk in db.execute(
        """
        SELECT e.lang,e.qid,e.cid,e.score,w.chunk FROM evaluation e
        JOIN windows w ON w.doc=e.doc WHERE e.task=?""",
        (task,),
    ):
        role = 'unjudged' if label is None else 'positive' if label > 0 else 'negative'
        key = lang, q, role
        score = float(scores[chunk - 1, 0])
        if key not in best or score > best[key][0]:
            best[key] = score, chunk, int(ids[chunk - 1, 0]), cid
    path = folder / f'{task}.csv'
    with path.with_suffix('.tmp').open('w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(
            [
                'task',
                'lang',
                'qid',
                'role',
                'score',
                'eval_chunk',
                'train_chunk',
                'cid',
                'evaluation_window',
                'training_window',
            ]
        )
        for (lang, q, role), (score, x, y, cid) in sorted(best.items(), key=lambda p: -p[1][0]):
            left, right = [
                db.execute('SELECT text FROM chunks WHERE id=?', (i,)).fetchone()[0] for i in (x, y)
            ]
            writer.writerow([task, lang, q, role, score, x, y, cid, left, right])
    path.with_suffix('.tmp').replace(path)
    print(task, 'distinct queries by best window cosine', path)
    for t in (0.70, 0.75, 0.80, 0.85, 0.90, 0.95):
        pos, added = set(), set()
        for (lang, q, role), row in best.items():
            if row[0] >= t:
                (pos if role == 'positive' else added).add((lang, q))
        print(
            f'{t:.2f} positive {len(pos)} distractor {len(added)} '
            f'additional {len(added-pos)} union {len(added|pos)}',
            flush=True,
        )


def run(a, pending, n, key, base, prior_scores, prior_ids, embed, search, revision):
    old, k = prior_ids.shape
    folder = a.root / 'boards' / a.model
    folder.mkdir(parents=True, exist_ok=True)
    scores = np.full((n, k), np.nan, dtype=prior_scores.dtype)
    ids = np.zeros((n, k), dtype=prior_ids.dtype)
    scores[:old], ids[:old] = prior_scores, prior_ids
    meta = json.loads((a.root / 'manifest.json').read_text())
    limit = n + meta['train_windows']
    final = a.root / f'{a.model}.npz'
    if final.exists():
        with np.load(final) as data:
            if str(data['key']) != key or str(data['revision']) != revision:
                raise ValueError('Existing rankings do not match inventory or model')
            scores[:], ids[:] = data['scores'], data['ids']
        if not np.isfinite(scores).all() or ids.min() <= n or ids.max() > limit:
            raise ValueError('Invalid combined ranking')
    with sqlite3.connect((a.root / 'inventory.db').resolve().as_uri() + '?mode=ro', uri=True) as db:
        tasks = [r[0] for r in db.execute('SELECT DISTINCT task FROM evaluation ORDER BY task')]
        only = getattr(a, 'only', None)
        if (only and only not in tasks) or set(a.first) - set(tasks):
            raise ValueError(f'Unknown task. Available: {tasks}')
        db.execute('PRAGMA temp_store=MEMORY')
        db.execute(
            'CREATE TEMP TABLE windows AS SELECT doc,chunk FROM locations WHERE chunk<=?', (n,)
        )
        db.execute('CREATE INDEX temp.windows_doc ON windows(doc)')
        for task in ([only] if only else dict.fromkeys(a.first + tasks)):
            rows = np.array(
                [
                    i - 1
                    for i, in db.execute(
                        """
                SELECT DISTINCT w.chunk FROM evaluation e JOIN windows w ON w.doc=e.doc
                WHERE e.task=? ORDER BY w.chunk""",
                        (task,),
                    )
                ],
                dtype=np.int64,
            )
            task_rows = rows
            all_rows = rows = rows[rows >= old]
            rows = rows[ids[rows, 0] == 0]
            print(task, len(rows), 'additional windows', flush=True)
            if len(rows):
                path = folder / f'{task}.npz'
                if path.exists():
                    with np.load(path) as cache:
                        if str(cache['key']) != key or str(cache['revision']) != revision:
                            raise ValueError(f'Incompatible checkpoint {path}')
                        if not np.array_equal(cache['rows'], all_rows):
                            raise ValueError(f'Changed benchmark membership in {path}')
                        ix = np.searchsorted(all_rows, rows)
                        saved = rows
                        scores[saved], ids[saved] = cache['scores'][ix], cache['ids'][ix]
                        if saved.size and (
                            not np.isfinite(scores[saved]).all()
                            or ids[saved].min() <= n
                            or ids[saved].max() > limit
                        ):
                            raise ValueError(f'Invalid rankings in {path}')
                todo = rows[ids[rows, 0] == 0]
                if len(todo):
                    plan = embed([pending[i - old] for i in todo])
                    # Rebase train indices to start after this task's local query rows.
                    shift = n - old - len(todo)
                    bank = [(p, [i - shift if i >= 0 else -1 for i in block]) for p, block in base]
                    values, local = search(plan + bank, len(todo), k)
                    scores[todo], ids[todo] = values, local + (n - len(todo))
                    tmp = path.with_suffix('.part.npz')
                    np.savez(
                        tmp,
                        key=key,
                        revision=revision,
                        rows=all_rows,
                        scores=scores[all_rows],
                        ids=ids[all_rows],
                    )
                    tmp.replace(path)
            if only:
                if (
                    not task_rows.size
                    or not np.isfinite(scores[task_rows]).all()
                    or (ids[task_rows].min() <= n or ids[task_rows].max() > limit)
                ):
                    raise ValueError('Missing or invalid task rankings')
                path = folder / f'{task}.complete.npz'
                tmp = path.with_suffix('.part.npz')
                np.savez(
                    tmp,
                    key=key,
                    revision=revision,
                    rows=task_rows,
                    scores=scores[task_rows],
                    ids=ids[task_rows],
                )
                tmp.replace(path)
                print(task, 'ranked windows including reused positives:', len(task_rows))
            report(db, folder, task, scores, ids)
            if only:
                return scores, ids
    if not np.isfinite(scores).all() or ids.min() <= n or ids.max() > limit:
        raise ValueError('Missing or invalid window rankings')
    return scores, ids
