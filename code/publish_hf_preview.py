#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.11"
# dependencies = ["huggingface_hub"]
# ///
"""Put a trained but unreleased model on its own branch of https://huggingface.co/freeideas/DecisionGator

    uv run --no-project --script code/publish_hf_preview.py --model FOLDER --branch preview-0.5 --card website/hf-preview/README.md

FOLDER holds model.onnx, tokenizer.json and manifest.json (what training/retrain.py leaves in runs/<name>/model). The
main branch, which is the released model, is not touched. The token comes from ~/creds.
"""
import argparse
import hashlib
import json
import subprocess
from pathlib import Path

REPO = 'freeideas/DecisionGator'


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--model', type=Path, required=True)
    ap.add_argument('--branch', required=True)
    ap.add_argument('--card', type=Path, required=True)
    args = ap.parse_args()
    if args.branch == 'main':
        raise SystemExit('main holds the released model; choose another branch')
    manifest = json.loads((args.model / 'manifest.json').read_text(encoding='utf-8'))
    if 'MiniLM' in manifest['base_model']:
        raise SystemExit('manifest.json names the wrong base model')
    for name in ('model.onnx', 'tokenizer.json'):
        with open(args.model / name, 'rb') as f:
            if hashlib.file_digest(f, 'sha256').hexdigest() != manifest['sha256'][name]:
                raise SystemExit(f'{name} does not match manifest.json')
    from huggingface_hub import CommitOperationAdd, HfApi
    token = subprocess.run(['uv', 'run', '-q', str(Path.home() / 'creds/creds.py'), 'get',
                            'passwords/huggingface/freeideas/token'], capture_output=True, text=True, check=True).stdout.strip()
    api = HfApi(token=token)
    api.create_branch(REPO, branch=args.branch, exist_ok=True)
    files = [CommitOperationAdd(name, str(args.model / name)) for name in ('model.onnx', 'tokenizer.json', 'manifest.json')]
    files.append(CommitOperationAdd('README.md', str(args.card)))
    print(api.create_commit(REPO, operations=files, revision=args.branch, commit_message=f'{manifest["model_id"]}, not a release').commit_url)


if __name__ == '__main__':
    main()
