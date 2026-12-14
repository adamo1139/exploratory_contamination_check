"""Judge the union of Qwen3 and KaLM top-five question pairs on a local vLLM server."""

import argparse
import json
import os
import sqlite3
import threading
from concurrent.futures import ThreadPoolExecutor, as_completed
from itertools import islice
from pathlib import Path

import requests

from decontaminate import load, SYSTEM, PROMPTS, fingerprint

from audit_stages import FIRST_PORT, JUDGE_CONCURRENCY, JUDGE_GPU_GROUPS, JUDGE as MODEL

BASE_URL = f"http://127.0.0.1:{FIRST_PORT}/v1"
LABELS = ['SAME', 'DIFFERENT', 'UNCERTAIN']
PROMPT = (
    SYSTEM
    + PROMPTS['factual']
    + (
        ' Return SAME only if answering either question fully answers the other. '
        'Return DIFFERENT for a different information need, including questions about '
        'the same topic or where one question is only a step in solving the other. '
        'Use UNCERTAIN when the text lacks context needed to decide. Return one label.'
    )
)
LOCAL = threading.local()


def body(model, test, train):
    return dict(
        model=model,
        temperature=0,
        max_tokens=16,
        stream=False,
        chat_template_kwargs={'enable_thinking': False},
        structured_outputs={'choice': LABELS},
        messages=[
            {'role': 'system', 'content': PROMPT},
            {'role': 'user', 'content': json.dumps([test, train], ensure_ascii=False)},
        ],
    )


def pairs(root, model):
    train, queries, qids, qscores = load(root, 'qwen8', 5)
    _, _, kids, kscores = load(root, 'kalm12', 5)
    for i, (lang, qid, test) in enumerate(queries):
        neighbors = {}
        for name, ids, scores in [('qwen8', qids, qscores), ('kalm12', kids, kscores)]:
            if len(set(ids[i])) != 5:
                raise ValueError('Repeated training ID in top five')
            for rank, j in enumerate(ids[i], 1):
                hit = neighbors.setdefault(int(j), {})
                hit[name + '_rank'] = rank
                hit[name + '_score'] = float(scores[i, rank - 1])
        for j, ranks in neighbors.items():
            text = train[j][0]
            key = fingerprint(body(model, test, text))
            yield key, dict(
                language=lang,
                query_id=qid,
                train_id=j,
                test_question=test,
                train_question=text,
                **ranks,
            )


def call(base, model, item):
    key, row = item
    if not hasattr(LOCAL, 'session'):
        LOCAL.session = requests.Session()
        LOCAL.session.trust_env = False
    token = os.getenv('VLLM_API_KEY')
    headers = {'Authorization': 'Bearer ' + token} if token else {}
    resp = LOCAL.session.post(
        base + '/chat/completions',
        headers=headers,
        allow_redirects=False,
        json=body(model, row['test_question'], row['train_question']),
        timeout=(10, 180),
    )
    if resp.status_code != 200:
        raise RuntimeError(f'vLLM HTTP {resp.status_code}: {resp.text[:300]}')
    data = resp.json()
    choice = data['choices'][0]
    label = (choice['message']['content'] or '').strip()
    if data['model'] != model or choice['finish_reason'] != 'stop' or label not in LABELS:
        raise ValueError(f'Unexpected model, finish reason or label for {key}')
    return key, label


def submit(tasks, db, base, model, workers):
    from itertools import cycle

    servers = cycle([base] if isinstance(base, str) else base)
    count = 0
    with ThreadPoolExecutor(max_workers=workers) as pool:
        while batch := list(islice(tasks, workers * 4 if count else 1)):
            failures = []
            for fut in as_completed(
                [pool.submit(call, next(servers), model, pair) for pair in batch]
            ):
                try:
                    key, label = fut.result()
                except Exception as exc:
                    failures.append(exc)
                    continue
                db.execute('INSERT OR REPLACE INTO verdicts VALUES (?,?)', (key, label))
                count += 1
                if count % 500 == 0:
                    print('Saved', count, flush=True)
                    db.commit()
            db.commit()
            if failures:
                raise RuntimeError('Stopped after a failed batch. Rerun to resume.') from failures[
                    0
                ]


def pending(root, model, done):
    seen = set(done)
    for key, row in pairs(root, model):
        if key not in seen:
            seen.add(key)
            yield key, row


def output_dir(root, model):
    return root / 'vllm' / fingerprint(body(model, '', ''))[:16]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=Path('results'))
    parser.add_argument('--model', default=MODEL)
    parser.add_argument('--base-url', default=BASE_URL)
    parser.add_argument('--workers', type=int, default=JUDGE_CONCURRENCY)
    parser.add_argument('--limit', type=int)
    parser.add_argument('--replicas', type=int, default=len(JUDGE_GPU_GROUPS))
    parser.add_argument('--preview', action='store_true', help='Count pending requests offline')
    args = parser.parse_args()
    if args.replicas < 1 or args.workers < 1 or (args.limit is not None and args.limit < 1):
        parser.error('replicas, workers and limit must be positive')
    directory = output_dir(args.root, args.model)
    directory.mkdir(parents=True, exist_ok=True)
    print('Output directory', directory)
    with sqlite3.connect(directory / 'progress.sqlite') as db:
        db.execute(
            'CREATE TABLE IF NOT EXISTS verdicts (key TEXT PRIMARY KEY, label TEXT NOT NULL)'
        )
        done = dict(db.execute('SELECT key,label FROM verdicts'))
        tasks = pending(args.root, args.model, done)
        if args.preview:
            print('Offline preview. Unique requests pending:', sum(1 for _ in tasks))
        else:
            if args.replicas > 1 and args.base_url != BASE_URL:
                parser.error('Multiple replicas use consecutive local ports starting at 8000')
            bases = (
                [f'http://127.0.0.1:{FIRST_PORT+i}/v1' for i in range(args.replicas)]
                if args.replicas > 1
                else [args.base_url.rstrip('/')]
            )
            submit(islice(tasks, args.limit), db, bases, args.model, args.workers)
            print('Saved judgments. Run evaluate_matches.py after all requests finish.')


if __name__ == '__main__':
    main()
