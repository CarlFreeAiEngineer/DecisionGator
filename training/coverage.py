#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.11"
# ///
"""Compare models on the public samples at equal coverage: when each accepts the same number of yeses, whose are wrong more often?

    uv run --script training/coverage.py 0.4.1=runs/a/public-baseline-0.4.1 new=runs/b/public-model

Reads the <dataset>.public.json files that training/inspect_run.py writes. A fixed 0.9 gate mixes two things: how well a
model orders the texts, and how sure of itself it is. Taking each model's N surest yeses (N is what the first model
accepts at 0.9) leaves only the first; the gate that gives N is printed too.
"""
import json
import sys
from pathlib import Path


def auc(pairs):
    """Chance that a random yes text gets a higher probability than a random no text."""
    ranked = sorted(pairs, key=lambda x: x[1])
    total, i, ranks = len(ranked), 0, 0.0
    while i < total:
        j = i
        while j < total and ranked[j][1] == ranked[i][1]:
            j += 1
        ranks += sum(y for y, _ in ranked[i:j]) * (i + j + 1) / 2
        i = j
    yes = sum(y for y, _ in pairs)
    return (ranks - yes * (yes + 1) / 2) / (yes * (total - yes))


def main():
    models = [(name, Path(folder)) for name, folder in (a.split('=', 1) for a in sys.argv[1:])]
    if not models:
        sys.exit(__doc__)
    for file in sorted(models[0][1].glob('*.public.json')):
        data = {name: json.loads((folder / file.name).read_text(encoding='utf-8')) for name, folder in models}
        n = sum(p >= .9 for _, p in data[models[0][0]])
        print(f'\n{file.name.split(".")[0]} ({len(data[models[0][0]])} texts; {models[0][0]} accepts {n} at 0.9)\n')
        print(f'| Model | Accepted at 0.9 | Wrong | Wrong among its {n} surest | Gate for {n} | Ordering (AUC) |')
        print('| --- | ---: | ---: | ---: | ---: | ---: |')
        for name, pairs in data.items():
            top = sorted(pairs, key=lambda x: -x[1])[:n]
            sure = [y for y, p in pairs if p >= .9]
            print(f'| {name} | {len(sure)} | {len(sure) - sum(sure)} | {n - sum(y for y, _ in top)} | '
                  f'{top[-1][1] if top else 1:.3f} | {auc(pairs):.3f} |')


if __name__ == '__main__':
    main()
