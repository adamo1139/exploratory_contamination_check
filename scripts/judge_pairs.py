"""Judge the union of Qwen3 and KaLM top-five question pairs on a local vLLM server."""

import argparse
import json
import os
import random
import sqlite3
import threading
import time
from concurrent.futures import ThreadPoolExecutor
from contextlib import ExitStack
from queue import SimpleQueue
from itertools import cycle, islice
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


def pairs(root, model, make_body=body):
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
            key = fingerprint(make_body(model, test, text))
            yield key, dict(
                language=lang,
                query_id=qid,
                train_id=j,
                test_question=test,
                train_question=text,
                **ranks,
            )


class TemporaryHTTPError(RuntimeError):
    pass


def call(base, model, item, request=None):
    delays = (0.25, 0.5, 1, 2, 4)
    for attempt in range(len(delays) + 1):
        try:
            return (request or request_verdict)(base, model, item)
        except (
            requests.ConnectionError,
            requests.Timeout,
            requests.exceptions.ChunkedEncodingError,
            TemporaryHTTPError,
        ) as exc:
            if hasattr(LOCAL, 'session'):
                LOCAL.session.close()
                del LOCAL.session
            if attempt == len(delays):
                raise RuntimeError(
                    f'{base} failed after {attempt+1} attempts for {item[0]}'
                ) from exc
            pause = delays[attempt] * random.uniform(0.75, 1.25)
            print(
                f'{base} {type(exc).__name__}: retry {attempt+1}/{len(delays)} in {pause:.2f}s',
                flush=True,
            )
            time.sleep(pause)


def post(base, route, payload):
    if not hasattr(LOCAL, 'session'):
        LOCAL.session = requests.Session()
        LOCAL.session.trust_env = False
    token = os.getenv('VLLM_API_KEY')
    headers = {'Authorization': 'Bearer ' + token} if token else {}
    resp = LOCAL.session.post(
        base + route,
        headers=headers,
        allow_redirects=False,
        json=payload,
        timeout=(10, 180),
    )
    if resp.status_code != 200:
        error = (
            TemporaryHTTPError if resp.status_code in (408, 429, 502, 503, 504) else RuntimeError
        )
        raise error(f'{base} HTTP {resp.status_code}: {resp.text[:300]}')
    return resp.json()


def request_verdict(base, model, item):
    key, row = item
    data = post(base, '/chat/completions', body(model, row['test_question'], row['train_question']))
    choice = data['choices'][0]
    label = (choice['message']['content'] or '').strip()
    if data['model'] != model or choice['finish_reason'] != 'stop' or label not in LABELS:
        raise ValueError(f'Unexpected model, finish reason or label for {key}')
    return key, label


def submit(tasks, db, base, model, workers, request=None):
    servers = [base] if isinstance(base, str) else list(base)
    tasks = iter(tasks)
    completed = SimpleQueue()
    count = 0
    failed = None
    with ExitStack() as stack:
        # Keep each thread's persistent connection on one replica. With fewer workers
        # than servers, rotate the extra endpoints through the available slots.
        slots = min(workers, len(servers))
        pools = []
        for i in range(slots):
            capacity = workers // slots + int(i < workers % slots)
            pool = stack.enter_context(ThreadPoolExecutor(max_workers=capacity))
            pools.append((pool, cycle(servers[i::slots])))

        active = {}

        def schedule(slot):
            pair = next(tasks, None)
            if pair is None:
                return
            pool, endpoints = pools[slot]
            endpoint = next(endpoints)
            future = (
                pool.submit(call, endpoint, model, pair, request)
                if request
                else pool.submit(call, endpoint, model, pair)
            )
            active[future] = (slot, endpoint)
            future.add_done_callback(completed.put)

        # Verify the first request before filling the queue.
        schedule(0)
        while active:
            future = completed.get()
            slot, endpoint = active.pop(future)
            try:
                key, label = future.result()
            except Exception as exc:
                if failed is None:
                    failed = (endpoint, exc)
                    print(f'{endpoint} failed. Saving remaining in-flight verdicts.', flush=True)
                continue
            db.execute('INSERT OR REPLACE INTO verdicts VALUES (?,?)', (key, label))
            count += 1
            if count % 500 == 0 or count == 1:
                db.commit()
                print('Saved', count, flush=True)
            if failed is None:
                if count == 1:
                    for i in range(workers):
                        schedule(i % slots)
                else:
                    schedule(slot)
        db.commit()
        if failed:
            endpoint, exc = failed
            raise RuntimeError(
                f'{endpoint} failed. Saved {count} verdicts this run. Rerun to resume.'
            ) from exc


def pending(root, model, done, make_body=body):
    seen = set(done)
    for key, row in pairs(root, model, make_body):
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
            print('Saved judgments. Run scripts/evaluate_matches.py after all requests finish.')


if __name__ == '__main__':
    main()
