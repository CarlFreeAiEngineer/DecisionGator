#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.11"
# dependencies = ["playwright"]
# ///
"""Check the try page in a real browser: what it downloads, and when.

    uv run tests/try_page_check.py [https://DecisionGator.com] [--open-only]

Opens /try.html?s=own in Chromium with a fresh profile and checks that
1. opening the page fetches none of the weights (about 580 MB),
2. pressing Run fetches them once, answers, and sends one counting request,
3. a second Run sends no second counting request,
4. a second visit is ready without a click and fetches no weights from the server.

Steps 2 to 4 download the whole component once from the address given; --open-only
stops after step 1. Uses the Chromium on the PATH (`chromium`), else Playwright's own
(`uv run --with playwright playwright install chromium`).
"""
import shutil
import sys
import tempfile
import time
from pathlib import Path

from playwright.sync_api import sync_playwright

args = [a for a in sys.argv[1:] if not a.startswith('--')]
BASE = (args[0] if args else 'https://DecisionGator.com').rstrip('/')
OPEN_ONLY = '--open-only' in sys.argv
URL = BASE + '/try.html?s=own'
# The browser keeps about 580 MB in its profile: put it on disk, since /tmp is often held in memory.
CACHE = Path.home() / '.cache'
CACHE.mkdir(exist_ok=True)
RUN_DONE = "document.querySelector('#run').textContent === 'Run' && !document.querySelector('#run').disabled"


def main():
    weights, pings, errors = [], [], []

    def seen(response):
        if response.from_service_worker:
            return  # answered from the copy kept in the browser, not by the server
        if '/weights-' in response.url:
            weights.append(response.url)
        if response.url.split('?')[0].endswith('/ran.txt'):
            pings.append(response.url)

    def new_page(context):
        page = context.new_page()
        page.on('pageerror', lambda error: errors.append(str(error)))
        return page

    def text(page, selector):
        return ' / '.join(page.inner_text(selector).split('\n')).strip(' /')

    def check(label, ok, detail=''):
        print(('ok   ' if ok else 'FAIL ') + label + (f': {detail}' if detail else ''), flush=True)
        if not ok:
            errors.append(label)

    with sync_playwright() as p, tempfile.TemporaryDirectory(dir=CACHE) as profile:
        system = shutil.which('chromium') or shutil.which('chromium-browser')
        context = p.chromium.launch_persistent_context(profile, headless=True, **({'executable_path': system} if system else {}))
        context.on('response', seen)
        page = new_page(context)
        page.goto(URL)
        time.sleep(6)
        check('opening the page fetches no weights', not weights, text(page, '#statusText'))
        if not OPEN_ONLY:
            page.click('#run')
            time.sleep(1)
            page.wait_for_function(RUN_DONE, timeout=900_000)
            check('first Run answers', 'Done in' in text(page, '#out'), text(page, '#out') + ' | ' + text(page, '#statusText'))
            check('first Run fetches each weights file once', len(weights) >= 1 and len(set(weights)) == len(weights), f'{len(weights)} files')
            page.wait_for_timeout(1000)  # not time.sleep: only a Playwright call lets its waiting events, such as this request, come in
            check('first Run is counted once', len(pings) == 1)
            page.click('#run')
            time.sleep(1)
            page.wait_for_function(RUN_DONE, timeout=120_000)
            time.sleep(1)
            check('second Run is not counted again', len(pings) == 1)
            time.sleep(5)  # let the browser finish keeping the last file
            page.close()
            weights.clear()
            page = new_page(context)
            page.goto(URL)
            page.wait_for_function("document.querySelector('#status').className === 'ready'", timeout=900_000)
            check('second visit is ready without a click and fetches no weights', not weights, f'cross-origin isolated: {page.evaluate("crossOriginIsolated")}')
        context.close()
    for error in errors:
        print('problem:', error)
    sys.exit(1 if errors else 0)


if __name__ == '__main__':
    main()
