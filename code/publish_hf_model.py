#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.11"
# dependencies = ["huggingface_hub"]
# ///
"""Put a released model on https://huggingface.co/freeideas/DecisionGator

    uv run --no-project --script code/publish_hf_model.py --bundle released/linux-x64 --full runs/<name>/checkpoint/best

--bundle is a native bundle with the release's model.onnx, tokenizer.json, manifest.json and notices/. --full is the
folder with the same weights at full size (model.safetensors, config.json, tokenizer files), which goes to full/ with
the release's manifest.json beside it: DecisionBench reads both. The card is website/hf-model/README.md. The token
comes from ~/creds.
"""
import argparse
import hashlib
import json
import subprocess
from pathlib import Path

REPO = 'freeideas/DecisionGator'
CARD = Path(__file__).resolve().parents[1] / 'website/hf-model/README.md'


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--bundle', type=Path, required=True)
    ap.add_argument('--full', type=Path, required=True)
    args = ap.parse_args()
    manifest = json.loads((args.bundle / 'manifest.json').read_text(encoding='utf-8'))
    if manifest['model_id'].replace('decisiongator-', '# DecisionGator ') + '\n' not in CARD.read_text(encoding='utf-8'):
        raise SystemExit(f'the card is not about {manifest["model_id"]}')
    for name in ('model.onnx', 'tokenizer.json'):
        with open(args.bundle / name, 'rb') as f:
            if hashlib.file_digest(f, 'sha256').hexdigest() != manifest['sha256'][name]:
                raise SystemExit(f'{name} does not match manifest.json')
    from huggingface_hub import CommitOperationAdd, HfApi
    token = subprocess.run(['uv', 'run', '-q', str(Path.home() / 'creds/creds.py'), 'get',
                            'passwords/huggingface/freeideas/token'], capture_output=True, text=True, check=True).stdout.strip()
    files = {name: args.bundle / name for name in ('model.onnx', 'tokenizer.json', 'manifest.json')}
    files |= {f'notices/{p.name}': p for p in (args.bundle / 'notices').iterdir() if p.is_file()}
    files |= {f'full/{p.name}': p for p in args.full.iterdir() if p.is_file()}
    files |= {'full/manifest.json': args.bundle / 'manifest.json', 'README.md': CARD}
    done = HfApi(token=token).create_commit(REPO, operations=[CommitOperationAdd(k, str(v)) for k, v in sorted(files.items())],
                                            commit_message=manifest['model_id'])
    print(done.commit_url)


if __name__ == '__main__':
    main()
