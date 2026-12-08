"""A small, safe Markdown to HTML renderer for text the site did not write itself: the news pieces (code/news_pages.py).

It knows only this much, and treats everything else as plain words:

- a blank line starts a new block; the lines of one paragraph are joined with a space
- "## " (or "### ") starts a heading, rendered one level down so the page's own h1 stays the only one
- a block whose lines all begin with "- " (or "* ") is a list; "> " lines are a quotation
- **bold**, *italic*, and [words](https://...) links, only to http:// or https:// addresses

Every character of the text is HTML-escaped, so nothing in it can become a tag, an attribute or a script; a link to
anything but http or https stays as its plain words. Standard library only.

    import news_markdown as markdown
    markdown.html("## Why\\n\\nIt is **plain**.")         # '<h2>Why</h2>\\n<p>It is <strong>plain</strong>.</p>'
"""

from __future__ import annotations

import re
from html import escape

LINK = re.compile(r"\[([^\]\n]+)\]\((https?://[^\s()<>\"]+)\)")
BOLD = re.compile(r"\*\*(?=\S)(.+?)(?<=\S)\*\*")
ITALIC = re.compile(r"(?<![*\w])\*(?=[^\s*])(.+?)(?<=[^\s*])\*(?![*\w])")
HEADING = re.compile(r"^(#{1,6})\s+(.*?)\s*#*\s*$")
ITEM = re.compile(r"^[-*]\s+")


def _emphasis(escaped: str) -> str:
    return ITALIC.sub(r"<em>\1</em>", BOLD.sub(r"<strong>\1</strong>", escaped))


def inline(text: str) -> str:
    """One line of words as safe HTML: escaped, with bold, italic and http(s) links."""
    out, last = [], 0
    for m in LINK.finditer(text):
        out.append(_emphasis(escape(text[last:m.start()], quote=False)))
        out.append(f'<a href="{escape(m.group(2), quote=True)}" rel="noopener">{_emphasis(escape(m.group(1), quote=False))}</a>')
        last = m.end()
    out.append(_emphasis(escape(text[last:], quote=False)))
    return "".join(out)


def _block(lines: list[str]) -> str:
    if len(lines) == 1 and (h := HEADING.match(lines[0])):
        level = min(6, max(2, len(h.group(1))))       # a "# " heading in a body is still under the page's h1
        return f"<h{level}>{inline(h.group(2))}</h{level}>"
    if all(ITEM.match(line) for line in lines):
        return "<ul>\n" + "\n".join(f"<li>{inline(ITEM.sub('', line))}</li>" for line in lines) + "\n</ul>"
    if all(line.startswith(">") for line in lines):
        words = " ".join(line[1:].strip() for line in lines)
        return f"<blockquote><p>{inline(words)}</p></blockquote>"
    return f"<p>{inline(' '.join(line.strip() for line in lines))}</p>"


def html(text: str) -> str:
    """A whole Markdown text as safe HTML blocks, one per line."""
    blocks, current = [], []
    for raw in text.replace("\r\n", "\n").split("\n"):
        line = raw.rstrip()
        if not line.strip():
            if current:
                blocks.append(current)
            current = []
        elif HEADING.match(line.strip()):           # a heading is a block of its own, blank line or not
            if current:
                blocks.append(current)
            blocks.append([line.strip()])
            current = []
        elif ITEM.match(line.strip()) and current and not all(ITEM.match(c) for c in current):
            blocks.append(current)                  # a list straight after a paragraph starts a block of its own
            current = [line.strip()]
        else:
            current.append(line.strip())
    if current:
        blocks.append(current)
    return "\n".join(_block(b) for b in blocks)
