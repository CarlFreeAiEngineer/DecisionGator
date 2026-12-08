#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.11"
# ///
"""Bring new news pieces to DecisionGator.com and build their pages (website/README.md, News).

The site is plain files, so this runs on the web host from a small checkout of this repository kept only for the
news (~/DecisionGatorNews, holding news/, website/sitemap.xml and the three code/ files the pages need). Run by
cron every 5 minutes, it fetches, brings in what is new in news/, then builds the pages into the site's folder with
code/news_pages.py (a deleted file's page goes too).

If every commit between HEAD and origin/main changes only news/ or files this checkout does not use (marketing
notes, reports), it fast-forwards. If one also changes the page code or website/sitemap.xml, it brings in only the
news/ folder as origin/main has it and leaves the rest for the next site deploy (code/publish_released.py
--site-only), whose pull passes over the news files already here. So a piece never waits for a deploy, and page
code never goes live without one. Prints one line saying what it did; exits 1 only when something failed.

Run: uv run code/pull_news.py [--repo PATH] [--site DIR] [--branch main]
"""

import argparse
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import news_pages  # noqa: E402 - beside this file, in the same folder

ROOT = Path(__file__).resolve().parent.parent
SITE = Path("/var/www/textautomationlib/DecisionGator")
# Files whose change waits for a deploy: what the news checkout uses besides news/ itself.
DEPLOYED = ("website/sitemap.xml", "code/news_pages.py", "code/news_markdown.py", "code/pull_news.py")


def git(repo: Path, *args: str) -> subprocess.CompletedProcess:
    return subprocess.run(["git", "-C", str(repo), *args], capture_output=True, text=True)


def changed(repo: Path, upstream: str) -> list[str]:
    """Every file any commit between HEAD and upstream touched (a file changed and changed back still counts)."""
    log = git(repo, "log", "--format=", "--name-only", "--no-renames", "-m", f"HEAD..{upstream}")
    diff = git(repo, "diff", "--name-only", "--no-renames", "HEAD", upstream)
    return sorted({line.strip() for line in (log.stdout + diff.stdout).splitlines() if line.strip()})


def pull_news(repo: Path = ROOT, branch: str = "main", folder: str = "news") -> tuple[bool, str]:
    """(it worked, one line saying what it did)."""
    upstream = f"origin/{branch}"
    r = git(repo, "fetch", "-q", "origin", branch)
    if r.returncode:
        return False, f"pull_news: fetch failed: {r.stderr.strip()}"
    head, there = git(repo, "rev-parse", "HEAD").stdout.strip(), git(repo, "rev-parse", upstream).stdout.strip()
    if head == there:
        return True, "pull_news: up to date, nothing to do"
    if git(repo, "merge-base", "--is-ancestor", "HEAD", upstream).returncode:
        return True, f"pull_news: this checkout has commits {upstream} lacks; nothing done (fix by hand)"
    files = changed(repo, upstream)
    news = [f for f in files if f.startswith(f"{folder}/")]
    others = [f for f in files if f in DEPLOYED]
    if others:
        if not news or git(repo, "diff", "--quiet", upstream, "--", folder).returncode == 0:
            return True, f"pull_news: page code changed and no news; nothing done, left for the next site deploy"
        r = git(repo, "restore", "--source", upstream, "--staged", "--worktree", "--", folder)
        if r.returncode:
            return False, f"pull_news: bringing in {folder}/ alone failed: {r.stderr.strip()}"
        return True, (f"pull_news: brought in {folder}/ alone as {there[:7]} has it ({', '.join(news)}); "
                      f"left for the next site deploy: {', '.join(others)}")
    r = git(repo, "merge", "--ff-only", "-q", upstream)
    if r.returncode:
        return False, f"pull_news: fast-forward failed: {r.stderr.strip()}"
    return True, (f"pull_news: brought in {len(news)} news file(s) ({head[:7]}..{there[:7]})"
                  + (f": {', '.join(news)}" if news else ""))


def main() -> int:
    ap = argparse.ArgumentParser(description="Bring in new news pieces and build their pages.")
    ap.add_argument("--repo", type=Path, default=ROOT)
    ap.add_argument("--site", type=Path, default=SITE, help="the site's top folder, where the pages go")
    ap.add_argument("--branch", default="main")
    a = ap.parse_args()
    ok, line = pull_news(a.repo, a.branch)
    try:
        count, written, removed = news_pages.build(a.repo / "news", a.site, a.repo / "website" / "sitemap.xml")
        line += f"; pages: {count} piece(s), {written} file(s) written, {removed} removed"
    except OSError as error:
        ok, line = False, line + f"; building the pages failed: {error}"
    print(line, flush=True)
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
