#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.11"
# ///
"""What is "90% sure" worth on real text, and how many labeled examples does it take to set your own cutoff?

    uv run --script code/pick_threshold.py

Uses the saved answers of 0.4.1 on three public, human-labeled sets (reports/public-benchmarks-v4.1/*.json). For each
set it (1) shows how often the yeses above fixed cutoffs were wrong, and (2) plays a user who labels N texts, takes the
lowest cutoff whose accepted yeses were wrong at most 5% of the time on those N, and then uses it on the other texts:
2,000 random draws with a fixed seed, reported on the texts the user had not labeled.
"""
import json
import random
import statistics
from pathlib import Path

FOLDER = Path(__file__).resolve().parents[1] / 'reports/public-benchmarks-v4.1'
SETS = {'sms_spam': 'Spam texts', 'rotten_tomatoes': 'Movie reviews', 'tweet_eval_offensive': 'Offensive tweets'}
TARGET = 0.05
DRAWS = 2000


def cutoff(labeled, target=TARGET):
    """Lowest probability p such that among labeled texts with probability >= p at most target were really a no."""
    best, wrong = None, 0
    ranked = sorted(labeled, key=lambda x: -x[0])
    for i, (p, y) in enumerate(ranked, 1):
        wrong += not y
        if wrong <= target * i and (i == len(ranked) or ranked[i][0] < p):
            best = p
    return best


def main():
    data = {}
    for name in SETS:
        rows = json.loads((FOLDER / f'{name}.json').read_text(encoding='utf-8'))['predictions']
        data[name] = [(r['p_yes'], r['label']) for r in rows]
    print('| Texts | Real yeses | Cutoff | Accepted | Wrong among them | Real yeses caught |\n| --- | ---: | ---: | ---: | ---: | ---: |')
    for name, rows in data.items():
        yes = sum(y for _, y in rows)
        for gate in (.5, .9, .95, .99):
            took = [y for p, y in rows if p >= gate]
            print(f'| {SETS[name]} ({len(rows)}) | {yes} | {gate} | {len(took)} | {len(took) - sum(took)} '
                  f'({1 - sum(took) / len(took):.1%}) | {sum(took) / yes:.0%} |')
        print(f'| {SETS[name]}: lowest cutoff with at most 5% wrong, all texts | | {cutoff(rows) or 0:.3f} | | | |')
    print('\n| Texts | Labeled | Usual cutoff (middle half) | Wrong among accepted, new texts | Worst 1 in 10 draws | '
          'Real yeses caught | No cutoff found |\n| --- | ---: | --- | ---: | ---: | ---: | ---: |')
    for name, rows in data.items():
        for n in (25, 50, 100, 200):
            rng = random.Random(f'{name}-{n}')
            gates, wrongs, caught, none = [], [], [], 0
            for _ in range(DRAWS):
                order = rng.sample(rows, len(rows))
                gate = cutoff(order[:n])
                if gate is None:
                    none += 1
                    continue
                rest = order[n:]
                took = [y for p, y in rest if p >= gate]
                gates.append(gate)
                wrongs.append(1 - sum(took) / len(took) if took else 0)
                caught.append(sum(took) / sum(y for _, y in rest))
            q = statistics.quantiles(gates, n=4)
            print(f'| {SETS[name]} | {n} | {q[1]:.2f} ({q[0]:.2f} to {q[2]:.2f}) | {statistics.mean(wrongs):.1%} | '
                  f'{statistics.quantiles(wrongs, n=10)[-1]:.1%} | {statistics.mean(caught):.0%} | {none / DRAWS:.0%} |')


if __name__ == '__main__':
    main()
