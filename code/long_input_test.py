#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.11"
# dependencies = ["pyarrow", "huggingface-hub"]
# ///
"""What happens if the released model is simply allowed to read 512 tokens instead of 256?

The library accepts up to 512; the limit is one number, `max_tokens`, in the bundle's manifest.json. Copy the
installed `decisiongator` package folder somewhere outside the repository, set that number to 512 there, then:

  uv run code/long_input_test.py --package FOLDER --jevbench CHECKOUT --out long.json   (hard questions over 256 tokens)
  uv run code/long_input_test.py --package FOLDER --reviews long --out reviews.json     (100 movie reviews; also: short)

FOLDER is the one that holds the copied `decisiongator`. Slow on a small CPU: 4 to 10 minutes each. Results:
reports/longer-input.md.
"""
import argparse
import json
import random
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def right(row):
    return max(sorted(row['probs']), key=row['probs'].get) == row['expected']


def jevbench(dg, folder):
    from jevbench_public import ask
    old = {r['id']: r for r in json.loads((ROOT / 'reports/jevbench-public.json').read_text(encoding='utf-8'))['answers']}
    rows = []
    for line in (folder / 'datasets/public/hard.jsonl').read_text(encoding='utf-8').splitlines():
        task = json.loads(line)
        if old[task['id']]['probs']:
            continue  # it fitted 256 tokens
        try:
            probs, error = ask(dg, task), None
        except Exception as e:  # noqa: BLE001 - still too long: recorded, not hidden
            probs, error = None, str(e)
        rows.append({'id': task['id'], 'family': task['family'], 'options': len(task['labels']),
                     'expected': str(task['expected']), 'probs': probs, 'error': error})
    fit = [r for r in rows if r['probs']]
    sure = [r for r in fit if max(r['probs'].values()) >= .9]
    print(f"{len(rows)} over 256 tokens, {len(fit)} fit 512, {sum(map(right, fit))} right, "
          f"{sum(1 / r['options'] for r in fit):.1f} by guessing, {sum(map(right, sure))} of {len(sure)} right at 0.9")
    return rows


def reviews(dg, size):
    import pyarrow.parquet as pq
    from huggingface_hub import hf_hub_download
    path = hf_hub_download('stanfordnlp/imdb', 'plain_text/test-00000-of-00001.parquet', repo_type='dataset')
    data = pq.read_table(path).to_pylist()
    random.Random(1224).shuffle(data)
    low, high = {'short': (100, 250), 'long': (290, 440)}[size]  # tokens, estimated as words * 1.33 + 12
    rows = []
    for r in data:
        text = r['text'].replace('<br />', ' ')
        tokens = int(len(text.split()) * 1.33) + 12
        if low < tokens <= high and sum(x['label'] == r['label'] for x in rows) < 50:
            rows.append({'label': r['label'], 'tokens': tokens, 'p': dg.is_yes_p(text, 'Is this movie review positive?')})
        if len(rows) == 100:
            break
    sure = [r for r in rows if r['p'] >= .9]
    print(f"{size}: {sum((r['p'] >= .5) == bool(r['label']) for r in rows)} of {len(rows)} right, "
          f"{len(sure)} yeses at 0.9, {sum(1 - r['label'] for r in sure)} wrong")
    return rows


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--package', type=Path, required=True)
    ap.add_argument('--jevbench', type=Path)
    ap.add_argument('--reviews', choices=('short', 'long'))
    ap.add_argument('--out', type=Path, required=True)
    args = ap.parse_args()
    if bool(args.jevbench) == bool(args.reviews):
        ap.error('give --jevbench or --reviews, one of them')
    sys.path[:0] = [str(args.package.resolve()), str(ROOT / 'code')]
    import decisiongator as dg
    if not Path(dg.__file__).is_relative_to(args.package.resolve()):
        sys.exit(f'loaded {dg.__file__}, not the copy')
    rows = jevbench(dg, args.jevbench) if args.jevbench else reviews(dg, args.reviews)
    args.out.write_text(json.dumps(rows, indent=1) + '\n', encoding='utf-8')


if __name__ == '__main__':
    main()
