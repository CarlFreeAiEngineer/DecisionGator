#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.10"
# dependencies = ["scikit-learn<1.10"]
# ///
"""Sorting short customer messages into 15 categories: DecisionGator with no training, against a plain
word-counting classifier (TF-IDF and logistic regression) trained on 5 to 100 labeled examples per category.

    uv run --no-project --with released/python/decisiongator-0.4.1-py3-none-linux_x86_64.whl \
        --script code/ticket_categories.py --data /tmp/dg-clinc [--per-class 10] [--baseline-only]

Data: the 15 banking intents of CLINC150 (oos-eval, CC BY 3.0), written by people. The question and the wording of
the options below were fixed before anything was scored. Results: reports/ticket-categories.md.
"""
import argparse
import json
import random
import statistics
import time
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
URL = 'https://raw.githubusercontent.com/clinc/oos-eval/master/data/data_full.json'
QUESTION = 'What does the customer want?'
OPTIONS = {
    'freeze_account': 'to freeze their bank account',
    'routing': 'to know the bank\'s routing number',
    'pin_change': 'to change or reset their PIN',
    'bill_due': 'to know when a bill is due',
    'pay_bill': 'to pay a bill',
    'account_blocked': 'to know why their account is blocked or on hold',
    'interest_rate': 'to know an interest rate',
    'min_payment': 'to know the minimum payment on a bill',
    'bill_balance': 'to know how much a bill is',
    'transfer': 'to move money from one account to another',
    'order_checks': 'to order new checks',
    'balance': 'to know how much money is in their account',
    'spending_history': 'to know how much they spent on something',
    'transactions': 'to see their recent transactions',
    'report_fraud': 'to report fraud on their card or account',
}


def baseline(train, test):
    from sklearn.feature_extraction.text import TfidfVectorizer
    from sklearn.linear_model import LogisticRegression
    from sklearn.pipeline import make_pipeline
    rows = []
    for size in (5, 10, 20, 50, 100):
        scores = []
        for seed in range(5):  # which examples you happen to label matters most when there are few
            chosen = [r for name in OPTIONS
                      for r in random.Random(f'{seed}-{name}').sample([t for t in train if t[1] == name], size)]
            model = make_pipeline(TfidfVectorizer(ngram_range=(1, 2), sublinear_tf=True), LogisticRegression(C=10, max_iter=2000))
            model.fit([t for t, _ in chosen], [n for _, n in chosen])
            scores.append(sum(p == n for p, (_, n) in zip(model.predict([t for t, _ in test]), test)) / len(test))
        begun = time.perf_counter()
        for text, _ in test[:200]:
            model.predict([text])
        rows.append({'examples_per_category': size, 'accuracy_mean': statistics.mean(scores), 'accuracy_min': min(scores),
                     'accuracy_max': max(scores), 'ms_per_message': (time.perf_counter() - begun) / len(test[:200]) * 1000})
        print(rows[-1], flush=True)
    return rows


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument('--data', type=Path, required=True, help='folder to keep the download in')
    parser.add_argument('--per-class', type=int, default=10, help='test messages per category for DecisionGator (30 is all)')
    parser.add_argument('--baseline-only', action='store_true')
    parser.add_argument('--output', type=Path, default=ROOT / 'reports/ticket-categories.json')
    args = parser.parse_args()
    args.data.mkdir(parents=True, exist_ok=True)
    source = args.data / 'data_full.json'
    if not source.is_file():
        urllib.request.urlretrieve(URL, source)
    data = json.loads(source.read_text(encoding='utf-8'))
    train = [(t, n) for t, n in data['train'] if n in OPTIONS]
    test = [(t, n) for t, n in data['test'] if n in OPTIONS]
    print(len(train), 'training and', len(test), 'test messages', flush=True)
    result = {'question': QUESTION, 'options': OPTIONS}
    sample = [r for name in OPTIONS for r in random.Random(f'20261223-{name}').sample([t for t in test if t[1] == name], args.per_class)]
    result['baseline_test_messages'] = len(sample)
    result['baseline'] = baseline(train, sample)
    if not args.baseline_only:
        from decisiongator import choose_p
        names = list(OPTIONS)
        choose_p('Hello', QUESTION, ['a greeting', 'a complaint'])  # load the model outside the timing
        answers = []
        for text, name in sample:
            begun = time.perf_counter()
            ranked = choose_p(text, QUESTION, list(OPTIONS.values()))
            answers.append({'text': text, 'right': name, 'answer': names[ranked[0][0]], 'p': ranked[0][1],
                            'second': names[ranked[1][0]], 'seconds': time.perf_counter() - begun})
            if len(answers) % 15 == 0:
                print(len(answers), sum(a['right'] == a['answer'] for a in answers) / len(answers), flush=True)
        result['decisiongator'] = {'messages': len(answers), 'answers': answers,
                                   'accuracy': sum(a['right'] == a['answer'] for a in answers) / len(answers),
                                   'median_seconds': statistics.median(a['seconds'] for a in answers)}
        for gate in (.5, .7, .9):
            taken = [a for a in answers if a['p'] >= gate]
            print(f'gate {gate}: takes {len(taken)}, right {sum(a["right"] == a["answer"] for a in taken)}')
        print('accuracy', result['decisiongator']['accuracy'], 'median seconds', result['decisiongator']['median_seconds'])
    args.output.write_text(json.dumps(result, indent=1, ensure_ascii=False) + '\n', encoding='utf-8')


if __name__ == '__main__':
    main()
