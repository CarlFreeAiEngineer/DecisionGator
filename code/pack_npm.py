#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.11"
# dependencies = ["nodejs-wheel>=24"]
# ///
"""Build the package published on npm: every platform's tested native library, without the 578 MB model.

    uv run --no-project --script code/pack_npm.py            # writes tmp/npm/decisiongator-<version>.tgz

The native files are taken, unchanged, from the released Node packages on the web host (each about 1 GB,
unpacked there), or, with --native-from 0.4.1, from that version's npm package: for a release that changes only
the model. Its manifests then come from released/<platform>/manifest.json, so put those in place first. javascript/model.cjs fetches the model on first use. .github/workflows/npm-package.yml
installs the result on Linux, macOS and Windows and asks it questions. How to publish: specs/npm.md.
"""
import argparse
import hashlib
import json
import shutil
import subprocess
import sys
import tarfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
JS = ROOT / 'javascript'
PLATFORMS = {'darwin-arm64': 'macos-arm64', 'linux-x64': 'linux-x64', 'win32-x64': 'windows-x64'}
REMOTE = '/home/ace/domains/decisiongator.com/files/{v}/node'
LEAVE_OUT = ('package/web', '*/model.onnx', '*c_smoke*', '*decisiongate.*', '*/decisiongator.lib', '*/decisiongator.h', '*/notices')


def fetch(host, version, platform, folder):
    kept = folder / f'native-{version}-{platform}.tgz'
    if not kept.exists():
        leave = ' '.join(f"--exclude='{x}'" for x in LEAVE_OUT)
        command = (f'd=$(mktemp -d) && tar xzf {REMOTE.format(v=version)}/decisiongator-{version}-{platform}.tgz -C "$d" {leave} '
                   f'&& tar czf - -C "$d" package/native; s=$?; rm -rf "$d"; exit $s')
        part = kept.with_suffix('.part')
        with part.open('wb') as out:
            subprocess.run(['ssh', host, command], stdout=out, check=True)
        part.rename(kept)
    return kept


def reuse(host, old, work):
    """Unpack an earlier npm package's native files and give them the new release's manifests."""
    kept = work / f'decisiongator-{old}-npm.tgz'
    if not kept.exists():
        subprocess.run(['scp', '-q', f'{host}:{REMOTE.format(v=old)}/{kept.name}', str(kept)], check=True)
    with tarfile.open(kept) as tar:
        tar.extractall(work, members=[m for m in tar if m.name.startswith('package/native/')], filter='data')
    for platform, folder in PLATFORMS.items():
        native = work / 'package/native' / platform
        manifest = json.loads((ROOT / 'released' / folder / 'manifest.json').read_text(encoding='utf-8'))
        for name, expected in manifest['sha256'].items():
            if (native / name).exists() and hashlib.sha256((native / name).read_bytes()).hexdigest() != expected:
                raise SystemExit(f'{platform}/{name} is not the file the new manifest names')
        for name in ('manifest.json', 'platform-parity.json', 'build-checks.json'):
            shutil.copy(ROOT / 'released' / folder / name, native / name)


def main():
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('--host', default='ace@ordinarydata.com')
    ap.add_argument('--native-from', metavar='VERSION', help='reuse the native files of this version\'s npm package')
    args = ap.parse_args()
    package = json.loads((JS / 'package.json').read_text(encoding='utf-8'))
    version = package['version']
    work = ROOT / 'tmp/npm'
    stage = work / 'package'
    shutil.rmtree(stage, ignore_errors=True)
    stage.mkdir(parents=True)
    if args.native_from:
        reuse(args.host, args.native_from, work)
    else:
        with ThreadPoolExecutor(3) as pool:
            for kept in pool.map(lambda p: fetch(args.host, version, p, work), PLATFORMS):
                with tarfile.open(kept) as tar:
                    tar.extractall(work, filter='data')
    for name in ('index.cjs', 'index.mjs', 'index.d.ts', 'model.cjs', 'cli.cjs'):
        shutil.copy(JS / name, stage / name)
    shutil.copy(JS / 'npm-README.md', stage / 'README.md')
    shutil.copy(ROOT / 'LICENSE', stage / 'LICENSE')
    for platform, folder in PLATFORMS.items():
        shutil.copytree(ROOT / 'released' / folder / 'notices', stage / 'notices' / platform)
    del package['scripts'], package['devDependencies'], package['exports']['./web']
    package.update(
        description='Ask a yes/no question about text and get a boolean. A small offline model in a native library: no API key, no server, no JSON to parse.',
        files=[f for f in package['files'] if f != 'web'] + ['notices'],
        keywords=['classification', 'text-classification', 'zero-shot', 'yes-no', 'decision', 'intent', 'offline', 'local-ai', 'on-device', 'nlp', 'llm', 'structured-output', 'onnx', 'jev'],
        homepage='https://DecisionGator.com/?s=npm', author='Carl Free (https://github.com/CarlFreeAiEngineer)',
        repository={'type': 'git', 'url': 'git+https://github.com/CarlFreeAiEngineer/DecisionGator.git', 'directory': 'javascript'},
        bugs='https://github.com/CarlFreeAiEngineer/DecisionGator/issues',
        os=['darwin', 'linux', 'win32'], cpu=['x64', 'arm64'])
    package['engines'] = {'node': '>=20'}
    (stage / 'package.json').write_text(json.dumps(package, indent=2) + '\n', encoding='utf-8')
    subprocess.run([str(Path(sys.executable).with_name('npm')), 'pack', '--pack-destination', str(work)], cwd=stage, check=True)


if __name__ == '__main__':
    main()
