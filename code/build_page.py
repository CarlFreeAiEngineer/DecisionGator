#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.11"
# dependencies = ["markdown>=3.6"]
# ///
"""Build website/<name>.html from website/<name>.md, with the head, style and footer of website/languages.html.

    uv run --no-project --script code/build_page.py tickets --date 2026-12-23 --description "One or two plain sentences."

The Markdown's first line is the h1 and the title. Relative addresses are kept as written.
"""
import argparse
import html
import json
import re
from pathlib import Path

import markdown

SITE = Path(__file__).resolve().parents[1] / 'website'


def main():
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('name')
    ap.add_argument('--date', required=True)
    ap.add_argument('--description', required=True)
    args = ap.parse_args()
    source = (SITE / f'{args.name}.md').read_text(encoding='utf-8')
    title = source.split('\n', 1)[0].removeprefix('# ').strip()
    page = (SITE / 'languages.html').read_text(encoding='utf-8')
    old_title = html.unescape(re.search(r'<title>(.*?)</title>', page).group(1))
    old_description = html.unescape(re.search(r'<meta name="description" content="(.*?)">', page).group(1))
    head, rest = page.split('<main>', 1)
    footer = rest[rest.index('<footer>'):]
    ld = re.search(r'(<script type="application/ld\+json">\n)(.*?)(\n</script>)', head, re.S)
    data = json.loads(ld.group(2))
    data.update(headline=title, description=args.description, url=f'https://DecisionGator.com/{args.name}.html', datePublished=args.date)
    head = head.replace(html.escape(old_title), html.escape(title)).replace(old_title, html.escape(title))
    head = head.replace(old_description, html.escape(args.description)).replace('/languages.', f'/{args.name}.')
    new = json.dumps(data, indent=1, ensure_ascii=False).replace('<', '\\u003c')
    head = re.sub(r'(<script type="application/ld\+json">\n).*?(\n</script>)', lambda m: m.group(1) + new + m.group(2), head, flags=re.S)
    body = markdown.markdown(source, extensions=['tables', 'fenced_code'])
    body = body.replace('<table>', '<div class="tablewrap"><table>').replace('</table>', '</table></div>')
    footer = footer.replace('/languages.md', f'/{args.name}.md')
    (SITE / f'{args.name}.html').write_text(f'{head}<main>\n{body}\n{footer}', encoding='utf-8')


if __name__ == '__main__':
    main()
