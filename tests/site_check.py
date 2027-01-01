#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.11"
# ///
"""Check the public site's pages for people, search engines and AI agents.

    uv run tests/site_check.py [https://DecisionGator.com]

Fetches each address and checks its status, type and a phrase it must hold,
including the Markdown forms served for `Accept: text/markdown`, and that the
JSON-LD in the home and facts pages parses.
"""
import json
import re
import sys
import urllib.request

BASE = (sys.argv[1] if len(sys.argv) > 1 else 'https://DecisionGator.com').rstrip('/')

# path, Accept header, expected type fragment, phrase the body must hold
CASES = [
    ('/', None, 'text/html', 'Now you can.'),
    ('/try.html', None, 'text/html', 'Try DecisionGator'),
    ('/sw.js', None, 'javascript', 'dg-web-'),
    ('/ran.txt', None, 'text/plain', 'ok'),
    ('/facts.html', None, 'text/html', '438 of 480'),
    ('/facts.md', None, 'markdown', 'These cases are machine-written'),
    ('/index.md', None, 'markdown', 'Now you can.'),
    ('/', 'text/markdown', 'markdown', 'Now you can.'),
    ('/facts.html', 'text/markdown', 'markdown', '438 of 480'),
    ('/news/', None, 'text/html', 'DecisionGator news'),
    ('/news/index.md', None, 'markdown', 'DecisionGator news'),
    ('/smaller.html', None, 'text/html', '55.8%'),
    ('/smaller.md', None, 'markdown', '55.8%'),
    ('/languages.html', None, 'text/html', 'Decisions.isYes'),
    ('/languages.md', None, 'markdown', 'Decisions.isYes'),
    ('/tickets.html', None, 'text/html', '88.7%'),
    ('/tickets.md', None, 'markdown', '88.7%'),
    ('/exam.html', None, 'text/html', '72 of them'),
    ('/exam.md', None, 'markdown', '72 of them'),
    ('/llms.txt', None, 'text/plain', 'exam.html'),
    ('/threshold.html', None, 'text/html', '42 of 605'),
    ('/threshold.md', None, 'markdown', '20.5%'),
    ('/injection.html', None, 'text/html', '60 of 60'),
    ('/injection.md', None, 'markdown', '60 of 60'),
    ('/questions.html', None, 'text/html', 'a dot with a hook on it'),
    ('/questions.md', None, 'markdown', 'a dot with a hook on it'),
    ('/schema.html', None, 'text/html', 'schema_enforcement_failed'),
    ('/schema.md', None, 'markdown', 'schema_enforcement_failed'),
    ('/llms.txt', None, 'text/plain', 'schema.html'),
    ('/contracts.html', None, 'text/html', 'One in eleven'),
    ('/contracts.md', None, 'markdown', 'One in eleven'),
    ('/llms.txt', None, 'text/plain', 'contracts.html'),
    ('/llms.txt', None, 'text/plain', 'threshold.html'),
    ('/llms.txt', None, 'text/plain', 'tickets.html'),
    ('/privacy.html', None, 'text/html', 'deleted after 12 months'),
    ('/privacy.md', None, 'markdown', 'deleted after 12 months'),
    ('/llms.txt', None, 'text/plain', 'smaller.html'),
    ('/llms.txt', None, 'text/plain', 'languages.html'),
    ('/sitemap.xml', None, 'xml', '/news/'),
    ('/robots.txt', None, 'text/plain', 'Sitemap:'),
]


PAGES = {'/', '/try.html', '/facts.html', '/smaller.html', '/languages.html', '/tickets.html', '/exam.html', '/threshold.html', '/injection.html', '/questions.html', '/contracts.html', '/privacy.html'}


def fetch(path, accept=None):
    req = urllib.request.Request(BASE + path, headers={'User-Agent': 'DecisionGator-site-check', **({'Accept': accept} if accept else {})})
    with urllib.request.urlopen(req, timeout=30) as resp:
        return resp.status, resp.headers.get('Content-Type', ''), resp.read().decode('utf-8')


def main():
    failures = 0
    for path, accept, ctype, phrase in CASES:
        try:
            status, got_type, body = fetch(path, accept)
            problems = [p for p, bad in [(f'status {status}', status != 200), (f'type {got_type}', ctype not in got_type), (f'missing "{phrase}"', phrase not in body)] if bad]
            if ctype == 'text/html' and not re.search(r'<link rel="icon" href="[^"]*</svg>">\s*<meta name="description" content="[^"]+">', body) and path in PAGES:
                problems.append('icon or description tag broken')
            if path in ('/', '/facts.html', '/smaller.html', '/languages.html', '/tickets.html', '/exam.html', '/threshold.html', '/injection.html', '/questions.html', '/contracts.html', '/privacy.html') and not accept:
                for block in re.findall(r'<script type="application/ld\+json">(.*?)</script>', body, re.S) or ['']:
                    try:
                        json.loads(block)
                    except ValueError:
                        problems.append('JSON-LD missing or invalid')
        except Exception as error:  # noqa: BLE001 - report any fetch failure as a failed check
            problems = [str(error)]
        label = f'{path}' + (f' (Accept: {accept})' if accept else '')
        print(('FAIL ' if problems else 'ok   ') + label + (': ' + '; '.join(problems) if problems else ''))
        failures += bool(problems)
    sys.exit(1 if failures else 0)


if __name__ == '__main__':
    main()
