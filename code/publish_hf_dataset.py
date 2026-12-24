#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.11"
# dependencies = ["huggingface_hub"]
# ///
"""Put our own open training data on Hugging Face: https://huggingface.co/datasets/freeideas/DecisionGator-yes-no

    uv run --no-project --script code/publish_hf_dataset.py [--build-only OUT]

Only records we wrote ourselves (CC0-1.0) go up, never the human-labeled sets of other people (data/human-*.jsonl,
data/reviews-v1.jsonl). The card is website/hf-dataset/README.md. The token comes from ~/creds.
"""
import argparse
import json
import shutil
import subprocess
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REPO = 'freeideas/DecisionGator-yes-no'
CONFIGS = {
    'yes_no': sorted((ROOT / 'data/v4').glob('*.jsonl')),
    'rule_pairs': [ROOT / 'data/policy-pairs-v1.jsonl'],
    'hard_negatives': [ROOT / 'data/hard-negatives-v1.jsonl'],
    'choices': [ROOT / f'data/{name}.jsonl' for name in ('choices', 'choices-v2', 'choices-v2-test')],
}


def build(out):
    seen = set()
    for config, files in CONFIGS.items():
        splits = {}
        for path in files:
            for text in path.read_text(encoding='utf-8').split('\n'):
                if not text.strip():
                    continue
                r = json.loads(text)
                assert r['license'] == 'CC0-1.0', (path.name, r['id'])
                assert r['id'] not in seen, f"{r['id']} twice"
                seen.add(r['id'])
                row = {'id': r['id'], 'group': r['group_id'], 'family': r['task_family'], 'text': r['content'],
                       'question': r['question']}
                if config == 'choices':
                    row['options'] = r['options']
                else:
                    row['yes_means'] = (r['criteria'] or {}).get('yes')
                    row['no_means'] = (r['criteria'] or {}).get('no')
                row['label'] = r['label']
                row['why'] = r['rationale']
                splits.setdefault(r['split'], []).append(row)
        for split, rows in splits.items():
            path = out / config / f'{split}.jsonl'
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(''.join(json.dumps(row, ensure_ascii=False) + '\n' for row in rows), encoding='utf-8')
            print(f'{config}/{split}: {len(rows)}')
    shutil.copy(ROOT / 'website/hf-dataset/README.md', out / 'README.md')


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument('--build-only', type=Path, metavar='OUT', help='write the files to OUT and stop')
    args = parser.parse_args()
    out = args.build_only or Path(tempfile.mkdtemp())
    out.mkdir(parents=True, exist_ok=True)
    build(out)
    if args.build_only:
        return
    from huggingface_hub import HfApi
    token = subprocess.run(['uv', 'run', '-q', str(Path.home() / 'creds/creds.py'), 'get',
                            'passwords/huggingface/freeideas/token'], capture_output=True, text=True, check=True).stdout.strip()
    api = HfApi(token=token)
    api.create_repo(REPO, repo_type='dataset', exist_ok=True)
    print(api.upload_folder(repo_id=REPO, repo_type='dataset', folder_path=out, commit_message='Data and card'))
    shutil.rmtree(out)


if __name__ == '__main__':
    main()
