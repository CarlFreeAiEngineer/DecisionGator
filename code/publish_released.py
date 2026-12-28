#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///
"""Publish the local released/ tree to https://DecisionGator.com/files/<version>/.

Maintainers only: needs SSH access to the web host. Writes SHA256SUMS.txt from
the local files, then copies everything with rsync into a versioned folder.
code/fetch_released.py reads that same SHA256SUMS.txt, so publishing a version
is what makes it downloadable. --site also deploys the pages in website/ and
rebuilds the news pages on the web host from what is pushed to GitHub (push
first); --site-only deploys just those.

  uv run code/publish_released.py --version 0.4.1
  uv run code/publish_released.py --version 0.4.1 --site
  uv run code/publish_released.py --site-only
  uv run code/publish_released.py --version 0.4.1 --dry-run
"""
import argparse
import hashlib
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_HOST = 'ace@ordinarydata.com'  # contabix (154.12.248.173), since 2026-12-16; ClawdBix (62.84.178.253) is gone
DEFAULT_REMOTE_DIR = '/home/ace/domains/decisiongator.com/files'
SITE_PAGES = {'index.html': 'index.html', 'try.html': 'try.html', 'files-index.html': 'files/index.html',
              'robots.txt': 'robots.txt', 'sitemap.xml': 'sitemap.xml', 'llms.txt': 'llms.txt', 'begging.jpg': 'begging.jpg',
              'sw.js': 'sw.js', 'ran.txt': 'ran.txt',  # the try page's keeper and its run counter (website/README.md)
              'facts.html': 'facts.html', 'facts.md': 'facts.md', 'index.md': 'index.md',
              'smaller.html': 'smaller.html', 'smaller.md': 'smaller.md',  # the write-up on shrinking the model
              'tickets.html': 'tickets.html', 'tickets.md': 'tickets.md',  # sorting tickets: no training against a trained classifier
              'exam.html': 'exam.html', 'exam.md': 'exam.md',  # the 231 public JevBench questions
              'threshold.html': 'threshold.html', 'threshold.md': 'threshold.md',  # how often "90% sure" is wrong, and picking a cutoff
              'injection.html': 'injection.html', 'injection.md': 'injection.md',  # prompt injection: spotting it, and being fooled by it
              'questions.html': 'questions.html', 'questions.md': 'questions.md',  # noticing questions in a live call
              'schema.html': 'schema.html', 'schema.md': 'schema.md',  # Claude 5.6 replies that miss their JSON schema
              'contracts.html': 'contracts.html', 'contracts.md': 'contracts.md',  # teaching it one kind of document, before and after
              'languages.html': 'languages.html', 'languages.md': 'languages.md',  # the page for Java, C#, Go and Node.js programmers
              'privacy.html': 'privacy.html', 'privacy.md': 'privacy.md',  # what the site keeps about visitors
              # the home page's 3D drawing (website/study-3d/README.md)
              'study-3d/scene.js': 'study-3d/scene.js',
              'study-3d/three.module.min.js': 'study-3d/three.module.min.js', 'study-3d/three.LICENSE': 'study-3d/three.LICENSE'}  # website/ name -> path under DecisionGator/
SKIP_DIRS = {'__pycache__', 'node_modules'}
# The news pages are built on the web host from a small checkout of this repository (website/README.md, News).
REPO_URL = 'https://github.com/CarlFreeAiEngineer/DecisionGator.git'
NEWS_CHECKOUT = 'DecisionGatorNews'  # under the SSH user's home
NEWS_FILES = ['/news/', '/website/sitemap.xml', '/code/news_pages.py', '/code/news_markdown.py', '/code/pull_news.py']


def sha256(path):
    digest = hashlib.sha256()
    with path.open('rb') as handle:
        while chunk := handle.read(1 << 20):
            digest.update(chunk)
    return digest.hexdigest()


def write_sums(source):
    lines = [f'# DecisionGator release files. Verify with: sha256sum -c SHA256SUMS.txt']
    for path in sorted(source.rglob('*')):
        if not path.is_file() or path.name == 'SHA256SUMS.txt' or path.suffix == '.part':
            continue
        if SKIP_DIRS & set(path.relative_to(source).parts):
            continue
        lines.append(f'{sha256(path)}  {path.relative_to(source).as_posix()}')
    (source / 'SHA256SUMS.txt').write_text('\n'.join(lines) + '\n')
    return len(lines) - 1


def publish_site(host, remote_dir, dry_run):
    site_root = remote_dir.rsplit('/files', 1)[0]
    with tempfile.TemporaryDirectory() as folder:  # laid out as on the server, so one connection sends every page
        for local, remote in SITE_PAGES.items():
            source = ROOT / 'website' / local
            if not source.is_file():
                sys.exit(f'{source} is missing')
            target = Path(folder) / remote
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy(source, target)
            print(f'{source.relative_to(ROOT)} -> {host}:{site_root}/{remote}')
        if not dry_run:
            # -c compares contents, as the copies have new dates; -O leaves the folders' own dates alone
            subprocess.run(['rsync', '-rczO', '-p', '--chmod=ugo=rwX,go-w', f'{folder}/', f'{host}:{site_root}/'], check=True)
    publish_news(host, site_root, dry_run)


def publish_news(host, site_root, dry_run):
    """Bring the web host's news checkout up to date (making it the first time) and build the news pages from it."""
    command = (f'test -d {NEWS_CHECKOUT}/.git || git clone -q --filter=blob:none --no-checkout {REPO_URL} {NEWS_CHECKOUT}; '
               f'cd {NEWS_CHECKOUT} && git sparse-checkout set --no-cone {" ".join(NEWS_FILES)} && git checkout -q main '
               f'&& git pull -q --ff-only && ~/.local/bin/uv run -q code/pull_news.py --site {site_root}')
    print(f'news pages: {host}:~/{NEWS_CHECKOUT} -> {site_root}/news/')
    if not dry_run:
        subprocess.run(['ssh', host, command], check=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument('--version', help='folder name on the server, for example 0.4.1')
    parser.add_argument('--site', action='store_true', help='also deploy the pages in website/')
    parser.add_argument('--site-only', action='store_true', help='deploy only the pages in website/')
    parser.add_argument('--source', type=Path, default=ROOT / 'released')
    parser.add_argument('--host', default=DEFAULT_HOST)
    parser.add_argument('--remote-dir', default=DEFAULT_REMOTE_DIR, help='directory on the web host (relative paths are under the SSH user home)')
    parser.add_argument('--dry-run', action='store_true')
    args = parser.parse_args()

    if not shutil.which('rsync'):
        sys.exit('rsync is required; install it with your package manager')
    if args.site_only:
        publish_site(args.host, args.remote_dir, args.dry_run)
        return
    if not args.version:
        parser.error('--version is required unless --site-only is given')
    if not args.source.is_dir():
        sys.exit(f'{args.source} does not exist')
    count = write_sums(args.source)
    print(f'{count} files listed in {args.source / "SHA256SUMS.txt"}')

    destination = f'{args.host}:{args.remote_dir}/{args.version}/'
    subprocess.run(['ssh', args.host, f'mkdir -p {args.remote_dir}/{args.version}'], check=True)
    command = ['rsync', '-az', '--partial', '--chmod=ugo=rwX,go-w']  # world-readable so the web server can serve; symbolic form works in both rsync and openrsync
    command += [f'--exclude={d}' for d in SKIP_DIRS] + ['--exclude=*.part']
    if args.dry_run:
        command.append('--dry-run')
    command += [f'{args.source}/', destination]
    subprocess.run(command, check=True)
    if not args.dry_run:
        # --chmod does not fix files that were already on the server unchanged; unreadable ones give users a 403
        subprocess.run(['ssh', args.host, f'chmod -R a+rX {args.remote_dir}/{args.version}'], check=True)
    print(f'published {args.version} to https://DecisionGator.com/files/{args.version}/')
    if args.site:
        publish_site(args.host, args.remote_dir, args.dry_run)


if __name__ == '__main__':
    main()
