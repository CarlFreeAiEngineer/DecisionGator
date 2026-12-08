#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.11"
# ///
"""Check the news pages (code/news_pages.py, code/news_markdown.py) and their pick-up (code/pull_news.py).

    uv run tests/news_check.py

Builds pages from made-up pieces in a temporary folder, checks what they show and what they escape, and runs
pull_news against throwaway git repositories: news alone is fast-forwarded; with page code changed too, only news/
is brought in; a deleted piece's page goes. Needs git; no network.
"""
import json
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

CODE = Path(__file__).resolve().parents[1] / 'code'
sys.path.insert(0, str(CODE))
import news_markdown  # noqa: E402
import news_pages  # noqa: E402
import pull_news  # noqa: E402

PIECE = """---
title: A "big" <headline> & more
date: 2026-12-08
story: N12
source: The Guardian
source_title: The original <story>
source_url: https://example.com/story?a=1&b=2
summary: One sentence about it.
---

First paragraph with **bold**, *italic* and a [link](https://example.com/x).

## Why it matters

- one
- two

> a quote

<script>alert(1)</script> and [bad](javascript:alert(1)).
"""


def ld(page):
    return [json.loads(b) for b in re.findall(r'<script type="application/ld\+json">(.*?)</script>', page, re.S)]


class Markdown(unittest.TestCase):
    def test_blocks(self):
        out = news_markdown.html('## Why\n\nIt is **plain**.\n- a\n- b\n\n> q')
        self.assertEqual(out, '<h2>Why</h2>\n<p>It is <strong>plain</strong>.</p>\n<ul>\n<li>a</li>\n<li>b</li>\n</ul>\n<blockquote><p>q</p></blockquote>')

    def test_everything_is_escaped_and_only_web_links_are_made(self):
        out = news_markdown.html('<img src=x onerror=alert(1)> [a](javascript:alert(1)) [b](http://x.example/"onmouseover=1)')
        self.assertNotIn('<img', out)
        self.assertNotIn('href="javascript', out)
        self.assertNotIn('<a ', out)                       # a quote in an address makes no link at all


class Pages(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        root = Path(self.tmp.name)
        self.news, self.out, self.map = root / 'news', root / 'site', root / 'sitemap.xml'
        self.news.mkdir()
        (self.news / 'README.md').write_text('not a piece\n')
        self.map.write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
                            '  <url><loc>https://DecisionGator.com/</loc></url>\n</urlset>\n')

    def tearDown(self):
        self.tmp.cleanup()

    def page(self, *parts):
        return (self.out.joinpath(*parts)).read_text(encoding='utf-8')

    def test_empty_folder_says_nothing_yet(self):
        self.assertEqual(news_pages.build(self.news, self.out, self.map)[0], 0)
        self.assertIn(news_pages.EMPTY, self.page('news', 'index.html'))
        self.assertIn(news_pages.EMPTY, self.page('news', 'index.md'))
        self.assertIn('<loc>https://DecisionGator.com/news/</loc>', self.page('sitemap.xml'))

    def test_a_piece_and_the_list(self):
        (self.news / '2026-12-08-big-news.md').write_text(PIECE)
        (self.news / '2026-12-01-older.md').write_text('---\ntitle: Older\ndate: 2026-12-01\nsummary: Before.\n---\n\nText.\n')
        (self.news / 'Bad Name.md').write_text('---\ntitle: Skipped\n---\n')
        self.assertEqual(news_pages.build(self.news, self.out, self.map)[0], 2)
        listing = self.page('news', 'index.html')
        self.assertLess(listing.index('big-news'), listing.index('older'))
        self.assertIn('One sentence about it.', listing)
        self.assertNotIn('Skipped', listing)
        page = self.page('news', '2026-12-08-big-news', 'index.html')
        self.assertEqual(page.count('<h1'), 1)
        self.assertIn('<h1>A "big" &lt;headline&gt; &amp; more</h1>', page)
        self.assertIn('8 December 2026', page)
        self.assertIn(news_pages.BYLINE, page)
        self.assertIn('<strong>bold</strong>', page)
        self.assertIn('<h2>Why it matters</h2>', page)
        self.assertNotIn('<script>alert', page)
        self.assertNotIn('href="javascript', page)
        self.assertIn('href="https://example.com/story?a=1&amp;b=2"', page)
        self.assertIn('The original &lt;story&gt;</a>, The Guardian.', page)
        self.assertIn(f'<a class="cta" href="/">{news_pages.CLOSE_LINK}</a>', page)
        self.assertIn('<link rel="canonical" href="https://DecisionGator.com/news/2026-12-08-big-news/">', page)
        self.assertIn('<meta name="description" content="One sentence about it.">', page)
        data = ld(page)[0]
        self.assertEqual((data['@type'], data['datePublished'], data['isBasedOn']), ('NewsArticle', '2026-12-08', 'https://example.com/story?a=1&b=2'))
        self.assertIn('First paragraph', self.page('news', '2026-12-08-big-news', 'index.md'))
        sitemap = self.page('sitemap.xml')
        self.assertIn('<loc>https://DecisionGator.com/</loc>', sitemap)
        self.assertIn('<loc>https://DecisionGator.com/news/2026-12-08-big-news/</loc><lastmod>2026-12-08</lastmod>', sitemap)

    def test_a_deleted_piece_goes_and_nothing_is_rewritten_needlessly(self):
        (self.news / '2026-12-08-a.md').write_text(PIECE)
        news_pages.build(self.news, self.out, self.map)
        self.assertEqual(news_pages.build(self.news, self.out, self.map), (1, 0, 0))
        (self.news / '2026-12-08-a.md').unlink()
        self.assertEqual(news_pages.build(self.news, self.out, self.map)[2], 1)
        self.assertFalse((self.out / 'news' / '2026-12-08-a').exists())
        self.assertNotIn('2026-12-08-a', self.page('sitemap.xml'))


def git(repo, *args):
    r = subprocess.run(['git', '-C', str(repo), *args], capture_output=True, text=True)
    assert r.returncode == 0, r.stderr
    return r.stdout.strip()


def commit(repo, files, message='change'):
    for name, text in files.items():
        (repo / name).parent.mkdir(parents=True, exist_ok=True)
        (repo / name).write_text(text)
    git(repo, 'add', '-A')
    git(repo, '-c', 'user.name=T', '-c', 'user.email=t@example.com', 'commit', '-q', '-m', message)
    git(repo, 'push', '-q', 'origin', 'main')


class PullNews(unittest.TestCase):
    def setUp(self):
        """A bare 'GitHub', the web host's news checkout, and a writer's checkout (NewsDesk, or a developer)."""
        self.tmp = tempfile.TemporaryDirectory()
        root = Path(self.tmp.name)
        origin, self.live, self.writer = root / 'origin.git', root / 'live', root / 'writer'
        subprocess.run(['git', 'init', '-q', '--bare', '-b', 'main', str(origin)], check=True)
        subprocess.run(['git', 'clone', '-q', str(origin), str(self.writer)], check=True, capture_output=True)
        git(self.writer, 'checkout', '-q', '-b', 'main')
        commit(self.writer, {'code/news_pages.py': 'v1\n', 'news/README.md': 'the folder\n'})
        subprocess.run(['git', 'clone', '-q', str(origin), str(self.live)], check=True)

    def tearDown(self):
        self.tmp.cleanup()

    def test_news_and_unused_files_are_fast_forwarded(self):
        self.assertEqual(pull_news.pull_news(self.live), (True, 'pull_news: up to date, nothing to do'))
        commit(self.writer, {'news/2026-12-08-a.md': '---\ntitle: A\n---\n'})
        commit(self.writer, {'marketing/log.md': 'a note\n', 'news/2026-12-09-b.md': '---\ntitle: B\n---\n'})
        ok, line = pull_news.pull_news(self.live)
        self.assertTrue(ok and 'brought in 2 news file(s)' in line and 'news/2026-12-09-b.md' in line, line)
        self.assertEqual(git(self.live, 'rev-parse', 'HEAD'), git(self.writer, 'rev-parse', 'HEAD'))

    def test_with_page_code_changed_only_the_news_folder_is_brought_in(self):
        before = git(self.live, 'rev-parse', 'HEAD')
        commit(self.writer, {'news/2026-12-08-a.md': '---\ntitle: A\n---\n'})
        commit(self.writer, {'code/news_pages.py': 'v2\n'})
        ok, line = pull_news.pull_news(self.live)
        self.assertTrue(ok and 'brought in news/ alone' in line and 'code/news_pages.py' in line, line)
        self.assertEqual(git(self.live, 'rev-parse', 'HEAD'), before)
        self.assertEqual((self.live / 'code' / 'news_pages.py').read_text(), 'v1\n')
        self.assertTrue((self.live / 'news' / '2026-12-08-a.md').is_file())
        ok, line = pull_news.pull_news(self.live)
        self.assertTrue(ok and 'no news; nothing done' in line, line)
        git(self.live, 'pull', '-q', '--ff-only')                     # the deploy's pull passes over the files already here
        self.assertEqual((self.live / 'code' / 'news_pages.py').read_text(), 'v2\n')
        self.assertEqual(git(self.live, 'status', '--porcelain'), '')

    def test_a_piece_taken_down_goes(self):
        commit(self.writer, {'news/2026-12-08-a.md': 'x\n', 'code/news_pages.py': 'v2\n'})
        pull_news.pull_news(self.live)
        self.assertTrue((self.live / 'news' / '2026-12-08-a.md').is_file())
        (self.writer / 'news' / '2026-12-08-a.md').unlink()
        commit(self.writer, {})
        pull_news.pull_news(self.live)
        self.assertFalse((self.live / 'news' / '2026-12-08-a.md').exists())
        self.assertTrue((self.live / 'news' / 'README.md').is_file())

    def test_it_builds_the_pages_and_prints_one_line(self):
        commit(self.writer, {'news/2026-12-08-a.md': PIECE})
        site = Path(self.tmp.name) / 'site'
        r = subprocess.run(['uv', 'run', '-q', '--script', str(CODE / 'pull_news.py'), '--repo', str(self.live), '--site', str(site)],
                           capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual(r.stdout.count('\n'), 1)
        self.assertIn('pages: 1 piece(s)', r.stdout)
        self.assertTrue((site / 'news' / '2026-12-08-a' / 'index.html').is_file())


if __name__ == '__main__':
    unittest.main(verbosity=2)
