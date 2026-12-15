"""Verify matching passage bodies against Chopper context and KEEP annotations."""

from collections import defaultdict, deque
import csv
import json
from pathlib import Path
import os

from compare_passage_bodies import normalized, tokens, reviewed_pairs

ROOT = Path('results/passage_review')


def kept_body(text, start, spans, passage):
    intervals = []
    for p, s, e in sorted(spans):
        if p != passage or e <= start:
            continue
        if not 0 <= s < e <= len(text):
            raise ValueError('Invalid KEEP offsets')
        s = max(s, start)
        if intervals and intervals[-1][1] >= s:
            intervals[-1][1] = max(intervals[-1][1], e)
        else:
            intervals.append([s, e])
    return ' … '.join(text[s:e].strip() for s, e in intervals if text[s:e].strip())


def verify(rows, source, groups):
    by_file = defaultdict(lambda: defaultdict(list))
    pairs = reviewed_pairs()
    for r in rows:
        by_file[r['file']][int(r['line'])].append(r)
    for name, targets in by_file.items():
        path = source / name
        labels = defaultdict(deque)
        with path.with_name(path.name.replace('ctx_', 'qw_')).open() as f:
            for line in f:
                label = json.loads(line)
                labels[label['dataset'], label['row']].append(label['spans'])
        with path.open() as f:
            for n, line in enumerate(f, 1):
                ctx = json.loads(line)
                ds, idx = ctx['dataset'], ctx['row']
                spans = labels[ds, idx].popleft()
                for r in targets.pop(n, []):
                    tid = int(r['train_id'])
                    group = groups[tid]
                    key = (r['task'], r['lang'], r['qid'], tid)
                    if [name, n, ds, idx] not in group[1] or pairs.get(key, '') != r[
                        'same_group_review'
                    ]:
                        raise ValueError(f'Group mismatch {key}')
                    pos = int(r['passage'])
                    text = ctx['passages'][pos]['text']
                    start = 0 if r['scope'] == 'full' else text.index('\n') + 1
                    target = text[start:]
                    orig = r['evaluation_text']
                    rule = {
                        'verbatim': str,
                        'normalized': normalized,
                        'word_tokens': lambda s: tokens(normalized(s)),
                    }[r['match']]
                    if (
                        rule(target) != rule(orig)
                        or text[:start].rstrip('\r\n') != r['removed_line']
                    ):
                        raise ValueError(f'Text mismatch {key}')
                    r.update(
                        dataset=ds,
                        source_row=idx,
                        train_question=ctx['question'],
                        answer=ctx.get('answer', ''),
                        body_keep=kept_body(text, start, spans, pos),
                    )
        if targets or any(labels.values()):
            raise ValueError(f'Incomplete alignment {name}')


def write_joint(rows):
    with open('docs/mteb_review/shortlist.csv') as f:
        questions = {(r['query_id'], r['train_id']): r['test_question'] for r in csv.DictReader(f)}
    grouped = defaultdict(list)
    for r in rows:
        if (
            r['task'] == 'HotpotQAHardNegatives'
            and r['same_group_review']
            and r['match'] != 'word_tokens'
            and float(r['score']) > 0
        ):
            grouped[r['same_group_review'], r['qid'], r['train_id']].append(r)

    def clean(text):
        return ' '.join(text.split()).replace('|', '&#124;')

    lines = [
        '# HotpotQA question and passage overlap',
        '',
        'Each entry links a reviewed training question group to a positive evaluation passage. The comparison removes one leading training line and permits Unicode NFKC, case folding and whitespace normalization. Verbatim means the body matches character for character. The excerpts show Chopper training KEEP labels within the body. Ellipses separate selected spans.',
        '',
        f'{len(grouped)} pairs across {len({q for _, q, _ in grouped})} evaluation questions. One evaluation question can appear under multiple training groups.',
        '',
        '## Equivalent questions with matching bodies',
        '',
        'In 19 of 20 cases the selected body text supports the requested answer fact, sometimes through an intermediate clue. The remaining case is *The Last Run*. These judgments concern the text of the passages. The evaluation labels identify relevant documents and do not establish which exact tokens should be kept.',
        '',
    ]
    prev = 'Equivalent'
    for (category, qid, tid), refs in sorted(grouped.items()):
        if category != prev:
            lines += ['## ' + category, '']
            prev = category
        lines += [
            f'### {qid} · training group {tid}',
            '',
            '**Evaluation**  ' + clean(questions['HotpotQAHardNegatives/' + qid, tid]),
            '',
            '**Training**  ' + clean(refs[0]['train_question']),
            '',
            '**Recorded training answer**  ' + clean(str(refs[0]['answer'])),
            '',
        ]
        if tid == '34655':
            lines += [
                'The matching KEEP sentence describes a guest appearance. A separate cast list names the actor but matches only after ignoring punctuation.',
                '',
            ]
        for r in refs:
            lines += [
                f'**{clean(r["removed_line"])}** · {r["match"]} · eval `{r["cid"]}` · `{r["file"]}:{r["line"]}` · passage {r["passage"]}',
                '',
                '> ' + (clean(r['body_keep']) or '*No KEEP text in this body.*'),
                '',
            ]
    (ROOT / 'joint.md').write_text('\n'.join(lines))


def main():
    source = Path(os.environ['CHOPPER_DATA']) / 'chopper_demo'
    with (ROOT / 'body_matches.csv').open() as f:
        rows = list(csv.DictReader(f))
    verify(rows, source, json.loads(Path('results/questions.json').read_text())[0])
    write_joint(rows)
    with (ROOT / 'verified.csv').open('w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    for task in sorted(set(r['task'] for r in rows)):
        for mode in ('verbatim', 'normalized', 'word_tokens'):
            group = [
                r
                for r in rows
                if r['task'] == task
                and float(r['score']) > 0
                and ['verbatim', 'normalized', 'word_tokens'].index(r['match'])
                <= ['verbatim', 'normalized', 'word_tokens'].index(mode)
            ]

            def count(rs):
                return len({(r['lang'], r['qid']) for r in rs})

            joint = [r for r in group if r['same_group_review']]
            print(
                task,
                mode,
                count(group),
                'body KEEP',
                count(r for r in group if r['body_keep']),
                'joint',
                count(joint),
                'joint KEEP',
                count(r for r in joint if r['body_keep']),
            )
            for category in sorted(set(r['same_group_review'] for r in joint)):
                selected = [r for r in joint if r['same_group_review'] == category]
                print(category, count(selected), count(r for r in selected if r['body_keep']))


if __name__ == '__main__':
    main()
