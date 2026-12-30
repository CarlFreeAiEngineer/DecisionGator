#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.11"
# dependencies = ["huggingface_hub"]
# ///
"""Put the try page on Hugging Face: https://huggingface.co/spaces/freeideas/DecisionGator

    uv run --no-project code/publish_hf_space.py WEB_FOLDER [--build-only OUT]

WEB_FOLDER is a complete browser bundle (index.js, worker.js, weights-*.bin, ...), copied from the
web host's files/<version>/web/. The page is website/try.html without what only works on our own
site: the service worker that keeps the download, and the count of runs. The Space's card and its
headers (the page needs cross-origin isolation to use all processor cores) are website/hf-space/README.md.
A Space holds 1 GB, old commits included, so before a new bundle (580 MB) the old one's four weights files must go for
good: HfApi().permanently_delete_lfs_files(REPO, files, repo_type='space', rewrite_history=True), with the files from
list_lfs_files. First compare their file_oid (SHA-256) with files/<old version>/web/ on the web host, the copy that
stays. Done 2026-12-30 for 0.5.0; the page answers wrongly or not at all for the few minutes in between.
The token comes from ~/creds. Afterwards open https://freeideas-decisiongator.static.hf.space/ and press Run.
"""
import argparse
import re
import shutil
import subprocess
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REPO = 'freeideas/DecisionGator'


def page():
    text = (ROOT / 'website/try.html').read_text(encoding='utf-8')

    def swap(old, new):
        nonlocal text
        if old not in text:
            raise SystemExit(f'try.html changed, update this script: {old[:70]!r} not found')
        text = text.replace(old, new)

    def cut(start, end):
        nonlocal text
        i = text.index(start)
        text = text[:i] + text[text.index(end, i):]

    text = re.sub(r'\./files/[\d.]+/web/', './web/', text)
    cut('// Resolves once the service worker', '// Phones:')
    cut('const WEB = new URL', 'const thermo =')
    cut('// A service worker (sw.js) then keeps it', 'const thermo =')
    cut('keeper.then(alreadyKept)', '// Counts the first finished run')
    cut('// Counts the first finished run', 'function show(lines)')
    swap("keeper.then(() => isYesP('warm up', 'Is this a warm-up?'))", "isYesP('warm up', 'Is this a warm-up?')")
    swap('    countRun();\n', '')
    swap('downloaded the first time you press RUN and then kept in your browser, so the next visit starts at once.',
         'downloaded when you press RUN and not before.')
    swap(" Each visit's first run is counted, with an empty request that carries none of your text.", '')
    swap('The first run downloads about 580 MB, once.', 'The first run downloads about 580 MB.')
    swap('<a href="./">Back to DecisionGator</a>', '<a href="https://DecisionGator.com/?s=hf-space">DecisionGator.com</a>')
    swap('<a href="/news/">News</a>', f'<a href="https://huggingface.co/{REPO}">The model</a>')
    swap('/privacy.html', 'https://DecisionGator.com/privacy.html')
    swap('<link rel="canonical" href="https://DecisionGator.com/try.html">\n', '')
    # The Space is shown in a frame, which other sites refuse to open in: open links in a new tab.
    return re.sub(r'<a href="(https://[^"]*)">', r'<a href="\1" target="_blank">', text)


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument('web', type=Path)
    parser.add_argument('--build-only', type=Path, metavar='OUT', help='write index.html and README.md to OUT and stop')
    args = parser.parse_args()
    out = args.build_only or Path(tempfile.mkdtemp())
    out.mkdir(parents=True, exist_ok=True)
    (out / 'index.html').write_text(page(), encoding='utf-8')
    shutil.copy(ROOT / 'website/hf-space/README.md', out / 'README.md')
    if args.build_only:
        return
    from huggingface_hub import HfApi
    token = subprocess.run(['uv', 'run', '-q', str(Path.home() / 'creds/creds.py'), 'get',
                            'passwords/huggingface/freeideas/token'], capture_output=True, text=True, check=True).stdout.strip()
    api = HfApi(token=token)
    api.create_repo(REPO, repo_type='space', space_sdk='static', exist_ok=True)
    api.upload_folder(repo_id=REPO, repo_type='space', folder_path=args.web, path_in_repo='web',
                      ignore_patterns=['READY', 'index.html', 'service-worker.js'], commit_message='Browser bundle')
    print(api.upload_folder(repo_id=REPO, repo_type='space', folder_path=out, commit_message='Page and card'))
    shutil.rmtree(out)


if __name__ == '__main__':
    main()
