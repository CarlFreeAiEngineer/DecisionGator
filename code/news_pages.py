#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.11"
# ///
"""Build the static news pages of DecisionGator.com from the Markdown files in news/ (website/README.md, News).

    uv run code/news_pages.py --out DIR [--news news] [--sitemap website/sitemap.xml]

DIR is the site's top folder. It writes news/index.html and news/index.md (every piece, newest first, or a line
saying there is nothing yet), news/<name>/index.html and news/<name>/index.md for each file news/<name>.md, and
sitemap.xml (website/sitemap.xml plus the news pages). The folder of a piece whose file is gone is removed. A file is
written only when its words changed, so running it every few minutes costs nothing. Prints one line.

The pieces come from NewsDesk, not from us, so everything in them is escaped (code/news_markdown.py) and only
http and https links are made. Standard library only.
"""

from __future__ import annotations

import argparse
import json
import re
import shutil
import sys
from datetime import date
from html import escape
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import news_markdown as markdown  # noqa: E402 - beside this file, in the same folder

ROOT = Path(__file__).resolve().parents[1]
BASE = "https://DecisionGator.com"
NAME = re.compile(r"[a-z0-9][a-z0-9-]{0,150}")
FIELDS = ("title", "date", "story", "source", "source_title", "source_url", "summary")
WEB_URL = re.compile(r"https?://[^\s<>\"]+")

LIST_TITLE = "DecisionGator news"
LIST_LEDE = ("Short pieces by the maker of DecisionGator about AI news that matters to people who build software: "
             "prices, outages, privacy, and small models that run on your own computer.")
LIST_ABOUT = ("Each piece starts from a story in the news and says, in plain words, what it means if you write "
              "software that has to make small decisions about text, and why some of those decisions belong inside your "
              "own program instead of on someone else's server.")
EMPTY = "Nothing here yet. The first piece is on its way."
BYLINE = "By Carl Free, the maker of DecisionGator."
SOURCE = "The story this is about:"
CLOSE_H = "Your software probably needs this."
CLOSE_T = ("DecisionGator answers a yes/no question about a piece of text inside your own program. A library, some "
           "arguments, a return value. No API key. No network. No begging for JSON.")
CLOSE_LINK = "See what DecisionGator does"
BACK = "All news"
MAKER = ('<p>Made by Carl Free (<a href="https://github.com/CarlFreeAiEngineer">@CarlFreeAiEngineer</a>), who trains '
         'small, specialized language models. DecisionGator is a project of <a href="https://ordinarydata.com/">'
         'Ordinary Data</a>. Questions? <a href="mailto:Carl@DecisionGator.com">Carl@DecisionGator.com</a></p>')
AUTHOR = {"@type": "Person", "name": "Carl Free", "url": "https://ordinarydata.com/resume/",
          "sameAs": ["https://github.com/CarlFreeAiEngineer"]}
PUBLISHER = {"@type": "Organization", "name": "Ordinary Data", "url": "https://ordinarydata.com/"}

# The same look as website/facts.html: plain HTML, inline CSS, no script.
STYLE = """<style>
  :root {
    --bg: #fbfaf7; --ink: #1c1b18; --muted: #5d5a52; --accent: #b3361c;
    --code-bg: #f1eee6; --rule: #e2ddd0;
  }
  @media (prefers-color-scheme: dark) {
    :root { --bg: #16150f; --ink: #ece8dd; --muted: #a8a294; --accent: #ff7a52; --code-bg: #23211a; --rule: #35322a; }
  }
  * { box-sizing: border-box; }
  body { margin: 0; background: var(--bg); color: var(--ink); font: 18px/1.55 Georgia, "Times New Roman", serif; }
  main { max-width: 760px; margin: 0 auto; padding: 48px 20px 80px; }
  h1 { font-size: 2.6rem; line-height: 1.1; margin: 0 0 .3em; letter-spacing: -.02em; }
  h1 small { display: block; font-size: 1.15rem; font-weight: normal; color: var(--muted); margin-top: .5em; letter-spacing: 0; line-height: 1.45; }
  h2 { font-size: 1.6rem; margin: 2em 0 .5em; line-height: 1.15; }
  h3 { font-size: 1.25rem; margin: 1.6em 0 .4em; }
  p, ul { margin: 0 0 1em; }
  blockquote { margin: 0 0 1em; padding: 0 0 0 1em; border-left: 3px solid var(--rule); color: var(--muted); }
  .muted { color: var(--muted); }
  a { color: var(--accent); }
  hr { border: 0; border-top: 1px solid var(--rule); margin: 2.5em 0; }
  .item { margin: 0 0 2em; }
  .item h2 { font-size: 1.4rem; margin: 0 0 .2em; }
  .item p { margin: 0 0 .3em; }
  .cta { display: inline-block; background: var(--accent); color: #fff; text-decoration: none; padding: 14px 22px; border-radius: 8px; font-weight: bold; font-size: 1.1rem; }
  .cta:hover { filter: brightness(1.1); }
  footer { margin-top: 4em; color: var(--muted); font-size: .9rem; }
  @media (max-width: 520px) { h1 { font-size: 2rem; } body { font-size: 17px; } }
</style>"""


def parse(text: str) -> tuple[dict, str]:
    """(the head's fields, the body) of a piece: a head between two "---" lines of `key: value`, then Markdown."""
    head, body = {}, text
    lines = text.replace("\r\n", "\n").split("\n")
    if lines and lines[0].strip() == "---":
        for n, line in enumerate(lines[1:], 1):
            if line.strip() == "---":
                body = "\n".join(lines[n + 1:])
                break
            key, sep, value = line.partition(":")
            if sep and key.strip() in FIELDS:
                head[key.strip()] = value.strip()
        else:
            head = {}
    return head, body.strip()


def day(value: str, name: str) -> date | None:
    for text in (value, name[:10]):
        try:
            return date.fromisoformat(text)
        except (TypeError, ValueError):
            continue
    return None


def read(file: Path) -> dict | None:
    """One piece, or None. Only plain lowercase names count; README.md and anything else is left out."""
    name = file.stem
    if file.suffix != ".md" or not NAME.fullmatch(name) or name == "readme":
        return None
    try:
        text = file.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError):
        return None
    head, body = parse(text)
    return {**head, "name": name, "body": body, "day": day(head.get("date", ""), name),
            "title": head.get("title") or name}


def pieces(folder: Path) -> list[dict]:
    """Every piece in the folder, newest first."""
    try:
        files = [f for f in folder.iterdir() if f.is_file()]
    except OSError:
        return []
    found = [p for f in files if (p := read(f))]
    return sorted(found, key=lambda p: (p["day"] or date.min, p["name"]), reverse=True)


def shown(d: date | None) -> str:
    return f"{d.day} {d:%B %Y}" if d else ""


def ld(data: dict) -> str:
    return json.dumps(data, ensure_ascii=True, indent=1).replace("<", "\\u003c").replace(">", "\\u003e").replace("&", "\\u0026")


def source_of(p: dict) -> str | None:
    url = p.get("source_url", "")
    return url if WEB_URL.fullmatch(url) else None


def frame(title: str, description: str, path: str, kind: str, data: dict, main: str) -> str:
    """A whole page: the head with its tags, `main`, and the site's foot."""
    url, e = BASE + path, (lambda s: escape(s, quote=True))
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{e(title)}{"" if title == LIST_TITLE else " - DecisionGator"}</title>
<link rel="icon" href="data:image/svg+xml,<svg xmlns=%22http://www.w3.org/2000/svg%22 viewBox=%220 0 100 100%22><text y=%22.9em%22 font-size=%2290%22>🐊</text></svg>">
<meta name="description" content="{e(description)}">
<link rel="canonical" href="{e(url)}">
<link rel="alternate" type="text/markdown" href="{e(url)}index.md">
<meta property="og:type" content="{kind}">
<meta property="og:site_name" content="DecisionGator">
<meta property="og:url" content="{e(url)}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(description)}">
<meta property="og:image" content="{BASE}/begging.jpg">
<meta name="twitter:card" content="summary_large_image">
<script type="application/ld+json">
{ld(data)}
</script>
{STYLE}
</head>
<body>
<main>
{main}
<footer>
  <p><a href="/">DecisionGator home</a> &middot; <a href="/news/">News</a> &middot; <a href="/try.html">Try it in your browser</a> &middot; <a href="/facts.html">Facts</a> &middot; <a href="index.md">This page as Markdown</a> &middot; <a href="/privacy.html">Privacy</a></p>
  {MAKER}
</footer>
</main>
</body>
</html>
"""


def close() -> str:
    """The end of every news page: what DecisionGator is, in the site's words, and the way to its main page."""
    e = lambda s: escape(s, quote=False)
    return (f'<hr>\n<h2>{e(CLOSE_H)}</h2>\n<p>{e(CLOSE_T)}</p>\n'
            f'<p style="text-align:center"><a class="cta" href="/">{e(CLOSE_LINK)}</a></p>')


def list_html(all_: list[dict]) -> str:
    e = lambda s: escape(s, quote=False)
    if all_:
        body = "\n".join(
            f'<article class="item"><h2><a href="/news/{p["name"]}/">{e(p["title"])}</a></h2>'
            + (f'<p class="muted"><time datetime="{p["day"].isoformat()}">{shown(p["day"])}</time></p>' if p["day"] else "")
            + (f'<p>{e(p["summary"])}</p>' if p.get("summary") else "") + "</article>" for p in all_)
    else:
        body = f"<p>{e(EMPTY)}</p>"
    main = f"<h1>{e(LIST_TITLE)} <small>{e(LIST_LEDE)}</small></h1>\n<p>{e(LIST_ABOUT)}</p>\n{body}\n{close()}"
    data = {"@context": "https://schema.org", "@type": "CollectionPage", "name": LIST_TITLE, "url": f"{BASE}/news/",
            "description": LIST_LEDE, "isPartOf": {"@type": "WebSite", "name": "DecisionGator", "url": f"{BASE}/"},
            "mainEntity": {"@type": "ItemList", "itemListElement": [
                {"@type": "ListItem", "position": n, "url": f"{BASE}/news/{p['name']}/", "name": p["title"]}
                for n, p in enumerate(all_, 1)]}}
    return frame(LIST_TITLE, LIST_LEDE, "/news/", "website", data, main)


def list_md(all_: list[dict]) -> str:
    lines = [f"# {LIST_TITLE}", "", LIST_LEDE, "", LIST_ABOUT, ""]
    for p in all_:
        lines += [f"## [{p['title']}]({BASE}/news/{p['name']}/)", ""]
        if p["day"]:
            lines += [shown(p["day"]), ""]
        if p.get("summary"):
            lines += [p["summary"], ""]
    if not all_:
        lines += [EMPTY, ""]
    lines += ["---", "", f"**{CLOSE_H}** {CLOSE_T} [{CLOSE_LINK}]({BASE}/)", ""]
    return "\n".join(lines)


def piece_html(p: dict) -> str:
    e = lambda s: escape(s, quote=False)
    path = f"/news/{p['name']}/"
    summary = p.get("summary") or p["title"]
    when = (f'<time datetime="{p["day"].isoformat()}">{shown(p["day"])}</time> &middot; ' if p["day"] else "")
    source = ""
    if url := source_of(p):
        source = (f'<p class="muted">{e(SOURCE)} <a href="{escape(url, quote=True)}" rel="noopener">'
                  f'{e(p.get("source_title") or url)}</a>' + (f', {e(p["source"])}' if p.get("source") else "") + ".</p>")
    main = f"""<article>
<h1>{e(p["title"])}</h1>
<p class="muted">{when}{e(BYLINE)}</p>
{markdown.html(p["body"])}
{source}
</article>
<p><a href="/news/">{e(BACK)}</a></p>
{close()}"""
    data = {"@context": "https://schema.org", "@type": "NewsArticle", "headline": p["title"][:110],
            "description": summary, "url": BASE + path, "mainEntityOfPage": BASE + path, "inLanguage": "en",
            "image": f"{BASE}/begging.jpg", "author": AUTHOR, "publisher": PUBLISHER,
            "about": {"@type": "SoftwareApplication", "name": "DecisionGator", "url": f"{BASE}/"}}
    if p["day"]:
        data["datePublished"] = data["dateModified"] = p["day"].isoformat()
    if url := source_of(p):
        data["isBasedOn"] = url
    return frame(p["title"], summary, path, "article", data, main)


def piece_md(p: dict) -> str:
    lines = [f"# {p['title']}", "", " ".join(x for x in (shown(p["day"]) + "." if p["day"] else "", BYLINE) if x), "",
             p["body"], ""]
    if url := source_of(p):
        lines += [f"{SOURCE} [{p.get('source_title') or url}]({url})" + (f", {p['source']}" if p.get("source") else "") + ".", ""]
    lines += ["---", "", f"**{CLOSE_H}** {CLOSE_T} [{CLOSE_LINK}]({BASE}/)", "", f"{BACK}: {BASE}/news/", ""]
    return "\n".join(lines)


def sitemap(base_xml: str, all_: list[dict]) -> str:
    """The site's own sitemap with the news list and every piece added before its end."""
    newest = next((p["day"] for p in all_ if p["day"]), None)
    rows = [f"  <url><loc>{BASE}/news/</loc>" + (f"<lastmod>{newest.isoformat()}</lastmod>" if newest else "") + "</url>"]
    rows += [f"  <url><loc>{BASE}/news/{p['name']}/</loc>" + (f"<lastmod>{p['day'].isoformat()}</lastmod>" if p["day"] else "")
             + "</url>" for p in all_]
    head, sep, tail = base_xml.rpartition("</urlset>")
    if not sep:
        head, tail = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n', "\n"
    return head.rstrip("\n") + "\n" + "\n".join(rows) + "\n</urlset>" + tail


def put(path: Path, text: str) -> bool:
    """Write the file if its words differ; readable by the web server. True when written."""
    path.parent.mkdir(parents=True, exist_ok=True)
    try:
        if path.read_text(encoding="utf-8") == text:
            return False
    except (OSError, UnicodeDecodeError):
        pass
    temp = path.with_name(path.name + ".tmp")
    temp.write_text(text, encoding="utf-8")
    temp.chmod(0o644)
    temp.replace(path)
    return True


def build(news: Path, out: Path, sitemap_src: Path) -> tuple[int, int, int]:
    """(pieces, files written, folders removed)."""
    all_ = pieces(news)
    written = put(out / "news" / "index.html", list_html(all_)) + put(out / "news" / "index.md", list_md(all_))
    for p in all_:
        written += put(out / "news" / p["name"] / "index.html", piece_html(p))
        written += put(out / "news" / p["name"] / "index.md", piece_md(p))
    names, removed = {p["name"] for p in all_}, 0
    for d in (out / "news").iterdir():
        if d.is_dir() and d.name not in names:
            shutil.rmtree(d)
            removed += 1
    try:
        base_xml = sitemap_src.read_text(encoding="utf-8")
    except OSError:
        base_xml = ""
    written += put(out / "sitemap.xml", sitemap(base_xml, all_))
    return len(all_), written, removed


def main() -> int:
    ap = argparse.ArgumentParser(description="Build the static news pages from news/*.md.")
    ap.add_argument("--out", type=Path, required=True, help="the site's top folder")
    ap.add_argument("--news", type=Path, default=ROOT / "news")
    ap.add_argument("--sitemap", type=Path, default=ROOT / "website" / "sitemap.xml")
    a = ap.parse_args()
    count, written, removed = build(a.news, a.out, a.sitemap)
    print(f"news_pages: {count} piece(s), {written} file(s) written, {removed} folder(s) removed", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
