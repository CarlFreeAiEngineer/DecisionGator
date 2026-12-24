#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.10"
# ///
"""DecisionGator on the 231 public questions of JevBench, the benchmark for decision models.

    git clone https://github.com/fstandhartinger/jevbench /tmp/jevbench
    uv run --no-project --with released/python/decisiongator-0.4.1-py3-none-linux_x86_64.whl \
        --script code/jevbench_public.py --jevbench /tmp/jevbench --out reports/jevbench-public.json
    uv run --script code/jevbench_public.py --report-only --out reports/jevbench-public.json

How each JevBench kind becomes a call was fixed before anything was scored, and nothing was tuned on these questions:
  noul   is_yes_p(state, instructions, criteria as given)
  choice choose_p(state, instructions, each option's description, or its name when it has none)
  score  choose_p(state, instructions, the description of each level)
A state that is a JSON object is passed as its JSON text. A question too long for the component's 256-token limit gets
no answer and counts as wrong, as it would in an application. No question here was used in training 0.4.1.
"""
import argparse
import json
import platform
import statistics
import subprocess
import time
from pathlib import Path

TIERS = ('easy', 'original', 'hard')


def ask(dg, task):
    q, labels = task['question'], task['labels']
    text = task['state'] if isinstance(task['state'], str) else json.dumps(task['state'], ensure_ascii=False)
    criteria = q.get('criteria')
    if q['type'] == 'noul':
        kw = {'criteria': {'yes': criteria['true'], 'no': criteria['false']}} if criteria else {}
        p = dg.is_yes_p(text, q['instructions'], **kw)
        return {'no': 1 - p, 'yes': p}
    if q['type'] == 'score':
        options = [str(criteria[int(name)]) for name in labels]
    else:
        options = [(criteria or {}).get(name) or name.replace('_', ' ') for name in labels]
    return {labels[i]: p for i, p in dg.choose_p(text, q['instructions'], options)}


def run(folder):
    import decisiongator as dg
    dg.is_yes_p('Hello.', 'Is this a greeting?')  # loading the model is not timed
    rows = []
    for tier in TIERS:
        for line in (folder / 'datasets/public' / f'{tier}.jsonl').read_text(encoding='utf-8').splitlines():
            task = json.loads(line)
            begun = time.perf_counter()
            try:
                probs, error = ask(dg, task), None
            except Exception as e:  # noqa: BLE001 - an error is a result here: the question got no answer
                probs, error = None, f'{type(e).__name__}: {e}'
            rows.append({'id': task['id'], 'tier': tier, 'family': task['family'], 'type': task['question']['type'],
                         'options': len(task['labels']), 'expected': str(task['expected']), 'probs': probs, 'error': error,
                         'seconds': round(time.perf_counter() - begun, 4)})
        print(tier, 'done', flush=True)
    commit = subprocess.run(['git', '-C', str(folder), 'rev-parse', 'HEAD'], capture_output=True, text=True).stdout.strip()
    return {'jevbench_commit': commit, 'decisiongator': '0.4.1', 'machine': platform.platform(), 'answers': rows}


def right(r):
    return bool(r['probs']) and max(sorted(r['probs']), key=r['probs'].get) == r['expected']


def line(name, rows):
    done = [r for r in rows if r['probs']]
    chance = sum(1 / r['options'] for r in rows)
    sure = [r for r in done if max(r['probs'].values()) >= .9]
    ms = f"{statistics.median(r['seconds'] for r in done) * 1000:.0f} ms" if done else '-'
    print(f"| {name} | {len(rows)} | {len(done)} | {sum(map(right, rows))} ({sum(map(right, rows)) / len(rows):.1%}) | "
          f"{sum(map(right, done)) / len(done) if done else 0:.1%} | {chance / len(rows):.1%} | {sum(map(right, sure))} of {len(sure)} | {ms} |")


def report(data):
    rows = data['answers']
    print('| Part | Questions | Fit the limit | Right, of all | Right, of those that fit | By guessing | Right when 90% sure | Median time |')
    print('| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |')
    for tier in TIERS:
        line(tier, [r for r in rows if r['tier'] == tier])
    line('all', rows)
    print()
    for kind in ('noul', 'choice', 'score'):
        line(kind, [r for r in rows if r['type'] == kind])
    print()
    for family in sorted({r['family'] for r in rows}):
        line(family, [r for r in rows if r['family'] == family])
    print('\nerrors:', sorted({(r['error'] or '')[:110] for r in rows}))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--jevbench', type=Path, help='a checkout of github.com/fstandhartinger/jevbench')
    ap.add_argument('--out', type=Path, required=True)
    ap.add_argument('--report-only', action='store_true')
    args = ap.parse_args()
    if not args.report_only:
        args.out.write_text(json.dumps(run(args.jevbench), indent=1, ensure_ascii=False) + '\n', encoding='utf-8')
    report(json.loads(args.out.read_text(encoding='utf-8')))


if __name__ == '__main__':
    main()
