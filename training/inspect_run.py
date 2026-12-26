"""Print what a retrain.py run got wrong, and score its bundle on the public human-labeled samples.

    uv run --with pyarrow training/inspect_run.py --run runs/human-v6-1 --public-data /tmp/dg-public-data \
        --only sms_spam --only rotten_tomatoes [--bundle runs/baseline-0.4.1]

1. Every Spam test item with its label and the run's p_yes (from runs/<name>/test-spam-test.json), mistakes marked.
2. With --public-data: the same samples and questions as code/public_benchmarks.py (reports/public-benchmarks-v4.1.md),
   scored with training/pipeline.py on the bundle (default runs/<name>/model): accuracy, balanced accuracy, and
   accepts at the 0.9 gate. Scored through pipeline.evaluate, not the release wheel, so compare against 0.4.1
   scored the same way (--bundle runs/baseline-0.4.1 downloads it when missing). ag_news and trec (pick one option)
   work too: --only ag_news. --whole scores every text of a test set instead of the 500 or 300 drawn.
3. With --contracts: the 160 questions of data/contracts-v1-test.jsonl, each on a short and a long piece
   (reports/longer-input.md), as code/contracts_test.py does with the library.
4. With --meetings FOLDER: the 345 lines of code/meeting_questions.py, downloaded into FOLDER (reports/meeting-questions.md).
"""
import argparse
import json
import sys
from pathlib import Path
from types import SimpleNamespace

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / 'code'))
from training import pipeline  # noqa: E402


def spam_items(run):
    records = {r['id']: r for r in pipeline.read_data([ROOT / 'data/spam-comments-test.jsonl'])}
    result = json.loads((run / 'test-spam-test.json').read_text())
    wrong = 0
    print(f'Spam test items ({result.get("count")} items, accuracy {result.get("accuracy")}); label 1 = yes:')
    for p in result['predictions']:
        r = records[p['id']]
        bad = (p['p_yes'] >= .5) != bool(p['label'])
        wrong += bad
        print(f'{"WRONG" if bad else "ok   "} label={p["label"]} p_yes={p["p_yes"]:.3f} q={r["question"]!r} text={r["content"]!r}')
    print(f'{wrong} wrong\n', flush=True)


def contracts(bundle, out):
    import contracts_test
    limit, pipeline.MAX_TOKENS = pipeline.MAX_TOKENS, 512
    output = out / 'contracts.scored.json'
    pipeline.evaluate(SimpleNamespace(command='evaluate', bundle=str(bundle), data=[str(ROOT / 'data/contracts-v1-test.jsonl')],
                                      extra_data=[], split='test', output=str(output)))
    pipeline.MAX_TOKENS = limit
    rows = [{'id': p['id'], 'label': p['label'], 'p': p['p_yes'], 'seconds': 0} for p in json.loads(output.read_text())['predictions']]
    print(f'CONTRACTS ({bundle}); seconds not measured')
    contracts_test.summary(rows)


def meetings(bundle, data, out):
    import meeting_questions as mq
    rows = mq.sample(data)
    records = out / 'meetings.records.jsonl'
    records.write_text(''.join(json.dumps({
        'schema_version': 1, 'id': f'{r["n"]}-{name}', 'group_id': str(r['n']), 'content': r['bare'], 'question': question,
        'criteria': None, 'task_family': 'meeting', 'rationale': 'public sample', 'provenance': {'type': 'public'},
        'license': 'CC-BY-4.0', 'review_status': 'public', 'split': 'test', 'label_type': 'binary',
        'label': int(r['kind'] == 'question')}) + '\n' for r in rows for name, question in mq.ASKS.items()), encoding='utf-8')
    output = out / 'meetings.scored.json'
    pipeline.evaluate(SimpleNamespace(command='evaluate', bundle=str(bundle), data=[str(records)], extra_data=[],
                                      split='test', output=str(output)))
    for p in json.loads(output.read_text())['predictions']:
        n, name = p['id'].split('-', 1)
        rows[int(n)][name] = p['p_yes']
    print(f'MEETINGS ({bundle})')
    mq.summary(rows)


def public_choice(name, spec, rows, indexes, bundle, out):
    first = {}  # pipeline.read_data refuses repeated inputs
    for i in indexes:
        first.setdefault(rows[i][0].strip().casefold(), rows[i])
    records = out / f'{name}.records.jsonl'
    records.write_text(''.join(json.dumps({
        'schema_version': 1, 'id': f'{name}-{k}', 'group_id': f'{name}-{k}', 'content': text, 'question': spec['question'],
        'criteria': None, 'task_family': name, 'rationale': 'public sample', 'provenance': {'type': 'public'},
        'license': 'see code/public_benchmarks.py', 'review_status': 'public', 'split': 'test',
        'label_type': 'choice', 'options': spec['options'], 'label': label}) + '\n'
        for k, (text, label) in enumerate(first.values())), encoding='utf-8')
    output = out / f'{name}.scored.json'
    pipeline.evaluate(SimpleNamespace(command='evaluate', bundle=str(bundle), data=[str(records)], extra_data=[],
                                      split='test', output=str(output)))
    result = json.loads(output.read_text())
    print(f'PUBLIC {name} ({bundle}): n={len(first)} right option={result["choice_accuracy"]:.1%}', flush=True)


def public(bundle, data, names, out, whole=False):
    import public_benchmarks as pb
    for name in names:
        spec = pb.DATASETS[name]
        pb.download(name, data)
        rows = pb.load(name, data)
        indexes = range(len(rows)) if whole else pb.sample(name, rows)
        if spec['kind'] == 'choice':
            public_choice(name, spec, rows, indexes, bundle, out)
            continue
        texts = sorted({rows[i][0] for i in indexes})  # pipeline.read_data refuses repeated inputs
        # ASCII-escaped JSON: pipeline.read_data splits on every Unicode line break, so raw U+2028 would cut a line
        records = out / f'{name}.records.jsonl'
        records.write_text(''.join(json.dumps({
            'schema_version': 1, 'id': f'{name}-{k}', 'group_id': f'{name}-{k}', 'content': t, 'question': spec['question'],
            'criteria': None, 'task_family': name, 'rationale': 'public sample', 'provenance': {'type': 'public'},
            'license': 'see code/public_benchmarks.py', 'review_status': 'public', 'split': 'test',
            'label_type': 'binary', 'label': 0}) + '\n' for k, t in enumerate(texts)), encoding='utf-8')
        output = out / f'{name}.scored.json'
        pipeline.evaluate(SimpleNamespace(command='evaluate', bundle=str(bundle), data=[str(records)], extra_data=[],
                                          split='test', output=str(output)))
        p_of = {texts[int(p['id'].rsplit('-', 1)[1])]: p['p_yes'] for p in json.loads(output.read_text())['predictions']}
        pairs = [(rows[i][1], p_of[rows[i][0]], rows[i][0]) for i in indexes]
        (out / f'{name}.public.json').write_text(json.dumps([[y, round(p, 5)] for y, p, _ in pairs]))  # for coverage.py
        n = len(pairs)
        right = sum((p >= .5) == bool(y) for y, p, _ in pairs)
        yes = [p for y, p, _ in pairs if y]
        no = [p for y, p, _ in pairs if not y]
        balanced = (sum(p >= .5 for p in yes) / len(yes) + sum(p < .5 for p in no) / len(no)) / 2
        accepted = [y for y, p, _ in pairs if p >= .9]
        print(f'PUBLIC {name} ({bundle}): n={n} accuracy={right / n:.1%} balanced={balanced:.1%} '
              f'accepted@0.9={len(accepted)} wrong_accepts={len(accepted) - sum(accepted)} '
              f'yeses_accepted={sum(accepted)}/{len(yes)}', flush=True)
        for y, p, text in pairs:
            if (p >= .5) != bool(y):
                print(f'  wrong label={y} p_yes={p:.3f} {text[:160]!r}')


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--run', type=Path, required=True)
    ap.add_argument('--bundle', type=Path, help='default: <run>/model')
    ap.add_argument('--public-data', type=Path, help='download folder outside the repository')
    ap.add_argument('--only', action='append', default=[])
    ap.add_argument('--whole', action='store_true', help='every text of each test set')
    ap.add_argument('--contracts', action='store_true')
    ap.add_argument('--meetings', type=Path, metavar='FOLDER')
    args = ap.parse_args()
    bundle = args.bundle or args.run / 'model'
    if args.bundle and not (bundle / 'manifest.json').is_file():
        from training.retrain import fetch_baseline  # downloads released 0.4.1 (about 600 MB)
        fetch_baseline(bundle)
    if not args.bundle:
        spam_items(args.run)
    if args.public_data:
        out = args.run / ('whole-' if args.whole else 'public-')
        out = out.with_name(out.name + bundle.name)
        out.mkdir(parents=True, exist_ok=True)
        public(bundle, args.public_data, args.only or ['sms_spam', 'rotten_tomatoes', 'tweet_eval_offensive'], out, args.whole)
    if args.contracts:
        out = args.run / ('contracts-' + bundle.name)
        out.mkdir(parents=True, exist_ok=True)
        contracts(bundle, out)
    if args.meetings:
        out = args.run / ('meetings-' + bundle.name)
        out.mkdir(parents=True, exist_ok=True)
        meetings(bundle, args.meetings, out)


if __name__ == '__main__':
    main()
