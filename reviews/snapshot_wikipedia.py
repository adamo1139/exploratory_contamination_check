"""Export a consistent Wikipedia Qwen/Bison snapshot via SSH and summarize it locally."""

import argparse
from collections import Counter, defaultdict
from contextlib import redirect_stdout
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

TASK = 'WikipediaRerankingMultilingual'
FILES = (
    'review.csv',
    'evaluation_refs.csv',
    'train_refs.csv',
    'boards.csv',
    'queries.csv',
    'coverage.csv',
    'status.json',
)


def prepare(root, out):
    import numpy as np
    import judge_passages as j

    with np.load(root / 'boards' / 'qwen8' / f'{TASK}.complete.npz') as data:
        rows, key = data['rows'], str(data['key'])
    meta = json.loads((root / 'manifest.json').read_text())
    ranks = j.rankings(
        root, meta['eval_windows'], meta['train_windows'], key, ('qwen8',), TASK, rows
    )
    run = j.j.fingerprint([j.REVISION, j.body('', ''), key])[:16]
    path = root / 'bison' / run / 'progress.sqlite'
    print('Snapshotting', path, flush=True)
    with sqlite3.connect(':memory:', uri=True) as db:
        with sqlite3.connect(path.resolve().as_uri() + '?mode=ro', uri=True) as src:
            src.backup(db, pages=1024)
        db.execute(
            'ATTACH DATABASE ? AS inv', ((root / 'inventory.db').resolve().as_uri() + '?mode=ro',)
        )
        counts = defaultdict(int)
        for (pair,) in db.execute('SELECT key FROM verdicts'):
            counts[int(pair.split('/')[0])] += 1
        k = ranks[0][1].shape[1]
        total = len(rows) * k
        done = sum(counts.values())
        if not done or max(counts.values()) > k:
            raise ValueError('Expected saved single-encoder judgments')
        j.export(out, db, ranks, rows, TASK)
        with (out / 'queries.csv').open() as f:
            if int(next(csv.DictReader(f))['pending_global']) != total - done:
                raise ValueError('Verdict keys outside selected rankings')
        with (out / 'coverage.csv').open('w', newline='') as f:
            w = csv.writer(f)
            w.writerow(['lang', 'qid', 'role', 'chunk', 'done', 'total'])
            for lang, qid, score, chunk in db.execute(
                '''SELECT DISTINCT e.lang,e.qid,e.score,l.chunk
                    FROM inv.evaluation e JOIN inv.locations l ON l.doc=e.doc WHERE e.task=?''',
                (TASK,),
            ):
                role = 'unjudged' if score is None else 'positive' if score > 0 else 'negative'
                w.writerow([lang, qid, role, chunk, counts.get(chunk, 0), k])
        (out / 'status.json').write_text(json.dumps(dict(run=run, done=done, total=total, k=k)))


def send():
    root = Path('/media/nvme_2tb/chopper/data/passages_wikipedia')
    with tempfile.TemporaryDirectory(dir=root) as tmp:
        with redirect_stdout(sys.stderr):
            prepare(root, Path(tmp))
        # Python 3.11 streaming tar does not accept compresslevel.
        with (
            gzip.GzipFile(fileobj=sys.stdout.buffer, mode='wb', compresslevel=2) as stream,
            tarfile.open(fileobj=stream, mode='w|') as tar,
        ):
            for name in FILES:
                tar.add(Path(tmp) / name, arcname=name)


def pull(host):
    base = Path('results/passage_review/wiki_bison')
    base.mkdir(exist_ok=True, parents=True)
    command = (
        'cd ~/projects/chopper/exploratory_contamination_check && '
        'PYTHONPATH=scripts:$PYTHONPATH /media/nvme_2tb/chopper/envs/embedding/bin/python - --send'
    )
    with tempfile.TemporaryDirectory(dir=base) as tmp:
        root = Path(tmp)
        with (root / 'transfer.tgz').open('wb') as stream:
            subprocess.run(
                ['ssh', '-T', host, command],
                input=Path(__file__).read_bytes(),
                stdout=stream,
                check=True,
            )
        with tarfile.open(root / 'transfer.tgz') as tar:
            for name in FILES:
                member = tar.getmember(name)
                if not member.isfile():
                    raise ValueError(name)
                with (root / name).open('wb') as f:
                    shutil.copyfileobj(tar.extractfile(member), f)
        (root / 'transfer.tgz').unlink()
        info = json.loads((root / 'status.json').read_text())
        dest = base / f"{info['run']}-{int(info['done'])}"
        if not dest.exists():
            root.rename(dest)
        return dest


def records(path):
    with path.open(newline='') as stream:
        yield from csv.DictReader(stream)


def analyze(root):
    print('Snapshot', root)
    info = json.loads((root / 'status.json').read_text())
    done, total = info['done'], info['total']
    print(f'{done:,}/{total:,} decisions ({done/total:.2%})')
    full = set()
    progress = defaultdict(Counter)
    for r in records(root / 'coverage.csv'):
        w = int(r['chunk'])
        n, k = int(r['done']), int(r['total'])
        if n == k:
            full.add(w)
        for scope in (r['role'], 'all'):
            c = progress[r['lang'], r['qid'], scope]
            c['done'] += n
            c['total'] += k
    decisions = Counter()
    best = defaultdict(dict)
    for r in records(root / 'review.csv'):
        label, w, rank = r['choice'], int(r['eval_window']), int(r['qwen8_rank'])
        decisions[label] += 1
        if w in full and label in ('SAME', 'PARTIAL'):
            for group in (label, 'union'):
                best[group][w] = min(rank, best[group].get(w, rank))
    decisions['DIFFERENT'] = done - sum(decisions.values())
    print('Pairs', dict(decisions))
    print(f'Fully judged windows: {len(full):,}. Flagged windows retained by depth')
    for label in ('SAME', 'PARTIAL', 'union'):
        print(label, [sum(r <= k for r in best[label].values()) for k in range(1, info['k'] + 1)])
    stats = defaultdict(Counter)
    for r in records(root / 'queries.csv'):
        lang, q = r['language'], r['qid']
        for scope, strict, partial in [
            ('positive', 'positive_hit', 'partial_positive_hit'),
            ('negative', 'negative_hit', 'partial_negative_hit'),
            ('all', 'any_hit', 'partial_hit'),
        ]:
            c = progress[lang, q, scope]
            if not c['total']:
                continue
            a, b = int(r[strict]), int(r[partial])
            for group in (lang, 'TOTAL'):
                s = stats[scope, group]
                s['started'] += int(c['done'] > 0)
                s['seen'] += int(a or b)
                if c['done'] == c['total']:
                    s['complete'] += 1
                    s['same'] += a
                    s['partial_only'] += b * (1 - a)
                    s['union'] += int(a or b)
    print(
        'Seen includes in-progress queries. SAME, partial-only, union and % use completed queries only.'
    )
    with (root / 'summary.csv').open('w', newline='') as f:
        writer = csv.writer(f)
        fields = ['started', 'seen', 'complete', 'same', 'partial_only', 'union']
        writer.writerow(['scope', 'language', *fields, 'rate'])
        for scope in ('positive', 'negative', 'all'):
            print(scope, '  lang  started    seen complete    SAME partial-only   union   rate')
            for lang in sorted(
                (l for t, l in stats if t == scope), key=lambda l: (l == 'TOTAL', l)
            ):
                s = stats[scope, lang]
                rate = f"{s['union']/s['complete']:.2%}" if s['complete'] else '-'
                writer.writerow([scope, lang, *(s[k] for k in fields), rate])
                if s['started'] or lang == 'TOTAL':
                    print(
                        f"{lang:>14} {s['started']:8} {s['seen']:7} {s['complete']:8} "
                        f"{s['same']:7} {s['partial_only']:12} {s['union']:7} {rate:>7}"
                    )


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('host', nargs='?', default='adamo@adamo-rigga')
    parser.add_argument('--send', action='store_true', help=argparse.SUPPRESS)
    parser.add_argument('--local', type=Path)
    args = parser.parse_args()
    if args.send:
        send()
    else:
        analyze(args.local or pull(args.host))
