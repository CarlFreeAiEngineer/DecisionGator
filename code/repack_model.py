#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///
"""Make the Java and full Node.js packages of a release that changes only the model, from the previous release's.

    uv run --no-project code/repack_model.py --old files/0.4.1 --new files/0.5.0 --old-version 0.4.1 --version 0.5.0

Run it where both release folders are (the web host). --new must already hold the native bundles
(code/rebundle.py) and web/ (web/build.mjs). The compiled Java classes and Node addons are taken
unchanged, so no compiler, Maven or second computer is needed; if java/src/main or javascript/src
changed since the old release, use java/build.py and code/remote_packages.py instead. The Java pom
and the JavaScript files come from this checkout, which must be at the new version.
"""
import argparse
import hashlib
import json
import shutil
import subprocess
import tarfile
import tempfile
import zipfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PLATFORMS = {'macos-arm64': 'darwin-arm64', 'linux-x64': 'linux-x64', 'windows-x64': 'win32-x64'}


def digest(path):
    with open(path, 'rb') as stream:
        return hashlib.file_digest(stream, 'sha256').hexdigest()


def java_bundle(args, platform):
    """The jar that holds one platform's bundle: the old jar's manifest, every bundle file and a new index of them."""
    bundle, prefix = args.new / platform, f'META-INF/decisiongator/{platform}/'
    old = args.old / f'java/decisiongator-java-{args.old_version}-{platform}.jar'
    out = args.new / f'java/decisiongator-java-{args.version}-{platform}.jar'
    files = sorted(p for p in bundle.rglob('*') if p.is_file())
    with zipfile.ZipFile(old) as source, zipfile.ZipFile(out, 'w', zipfile.ZIP_DEFLATED) as jar:
        jar.writestr('META-INF/MANIFEST.MF', source.read('META-INF/MANIFEST.MF'))
        for path in files:
            jar.write(path, prefix + path.relative_to(bundle).as_posix())
        jar.writestr(prefix + 'bundle.index', ''.join(f'{digest(p)}\t{p.relative_to(bundle).as_posix()}\n' for p in files))
    return out


def java_small(args, suffix):
    """The jar with the classes, and those with the sources and the documentation: only the version changes."""
    old = args.old / f'java/decisiongator-java-{args.old_version}{suffix}.jar'
    out = args.new / f'java/decisiongator-java-{args.version}{suffix}.jar'
    with zipfile.ZipFile(old) as source, zipfile.ZipFile(out, 'w', zipfile.ZIP_DEFLATED) as jar:
        for info in source.infolist():
            data = source.read(info)
            if info.filename.endswith('/pom.xml'):
                data = (ROOT / 'java/pom.xml').read_bytes()
            elif info.filename.endswith('/pom.properties') or suffix == '-javadoc' and info.filename.endswith('.html'):
                data = data.replace(args.old_version.encode(), args.version.encode())
            jar.writestr(info, data)
    return out


def node(args, platform):
    npm = PLATFORMS[platform]
    out = args.new / f'node/decisiongator-{args.version}-{npm}.tgz'
    with tempfile.TemporaryDirectory(dir=args.new) as folder:
        package = Path(folder) / 'package'
        shutil.copytree(args.new / platform, package / 'native' / npm)
        addon = f'package/native/{npm}/decisiongator.node'
        with tarfile.open(args.old / f'node/decisiongator-{args.old_version}-{npm}.tgz') as tar:
            tar.extract(addon, folder, filter='data')
        shutil.copytree(args.new / 'web', package / 'web')
        listed = json.loads((ROOT / 'javascript/package.json').read_text(encoding='utf-8'))
        if listed['version'] != args.version:
            raise SystemExit(f'javascript/package.json is at {listed["version"]}')
        for name in [f for f in listed['files'] if f not in ('native', 'web', 'LICENSE')] + ['package.json']:
            shutil.copy(ROOT / 'javascript' / name, package / name)
        shutil.copy(ROOT / 'LICENSE', package / 'LICENSE')
        subprocess.run(['tar', '--owner=0', '--group=0', '-czf', str(out), '-C', folder, 'package'], check=True)
    out.with_name(out.name + '.sha256').write_text(f'{digest(out)}  {out.name}\n')
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--old', type=Path, required=True)
    ap.add_argument('--new', type=Path, required=True)
    ap.add_argument('--old-version', required=True)
    ap.add_argument('--version', required=True)
    args = ap.parse_args()
    for name in ('java', 'node'):
        (args.new / name).mkdir(exist_ok=True)
    if f'<version>{args.version}</version>' not in (ROOT / 'java/pom.xml').read_text(encoding='utf-8'):
        raise SystemExit('java/pom.xml is at another version')
    shutil.copy(ROOT / 'java/pom.xml', args.new / f'java/decisiongator-java-{args.version}.pom')
    with ThreadPoolExecutor(4) as pool:
        jobs = [pool.submit(java_small, args, s) for s in ('', '-sources', '-javadoc')]
        jobs += [pool.submit(make, args, p) for make in (java_bundle, node) for p in PLATFORMS]
        for job in jobs:
            print(job.result(), flush=True)


if __name__ == '__main__':
    main()
