# Website

The public page at <https://DecisionGator.com/>. The web host, its folder and its Caddy rules are in [../specs/web-host.md](../specs/web-host.md) (contabix since 2026-12-16; the old addresses on `62-84-178-253.sslip.io` died with ClawdBix). It brags about the project and sends people to the repository; it does not list downloads.

- `index.html` deploys to `DecisionGator/index.html` on the server.
- `try.html` deploys to `DecisionGator/try.html`: an editable, runnable JavaScript example. It imports the browser component from `files/<version>/web/index.js` on the same server (the version is written into the page; update it when publishing a new release) and downloads the 580 MB component only when the visitor first presses Run (since 2026-12-09; before that every visitor was sent all of it on opening the page). `sw.js`, a service worker at the site's top folder, then keeps the files of `files/<version>/web/` in the browser, so a second visit loads from the browser's own copy as the page opens and asks the server for nothing; a new version's files replace the old ones. The first finished run of a visit fetches `ran.txt`, an empty request that is counted as the step `run` ([../specs/marketing.md](../specs/marketing.md)). `uv run tests/try_page_check.py` checks all of this in a real browser (it downloads the component once; `--open-only` does not). The web host sends `Cache-Control: no-store` for everything under `DecisionGator/`: browsers do not keep files this large in their ordinary cache, and without one an update to a page is live at once.
- `hf-space/README.md` is the card and headers of the same try page on Hugging Face, https://huggingface.co/spaces/freeideas/DecisionGator (since 2026-12-22, a second home if our web host is down). `code/publish_hf_space.py` builds that page from `try.html` and uploads it: run it again after changing `try.html` or releasing a new version.
- `sw.js` and `ran.txt` deploy to the site's top folder (above).
- `robots.txt`, `sitemap.xml`, `llms.txt` (a plain description for AI assistants) and `begging.jpg` (the picture shown when a link to the site is pasted somewhere) deploy to the site's top folder.
- `facts.html` (with `facts.md`) is the facts page for AI assistants: plain sentences, a working example, structured data. `index.md` is the home page as Markdown. Both `.md` files are linked from their page's head and served at `/` and `/facts.html` when a reader asks for `Accept: text/markdown` (a rule in the `@dgdomain` block, [../specs/web-host.md](../specs/web-host.md)). When the home page's words change, change `index.md` too; when a fact changes, change `facts.md` and `facts.html` together, and the JSON-LD in `index.html` and `facts.html`.
- `smaller.html` (with `smaller.md`, its source: rebuild the HTML when the Markdown changes) is the write-up on how the model went from 872 MB to 578 MB, for programmers and search engines.
- `languages.html` (with `languages.md`, its source, built the same way from `smaller.html`'s head and style) is the page for programmers outside Python: the same call from Java, C#, Go and Node.js, the benefits and the weak spots.
- `tickets.html` (with `tickets.md`, its source, built by `code/build_page.py`) answers "do I need an LLM to sort support tickets?" with [a measurement](../reports/ticket-categories.md).
- `exam.html` (with `exam.md`, its source, built the same way) is DecisionGator on the 231 public questions of JevBench ([report](../reports/jevbench-public.md)).
- `threshold.html` (with `threshold.md`, its source, built the same way) shows how often "90% sure" is wrong on real text and how to pick a cutoff; its numbers come from `code/pick_threshold.py`.
- `injection.html` (with `injection.md`, its source, built the same way) is DecisionGator against prompt injection, as a detector and as a target ([report](../reports/prompt-injection.md)).
- `questions.html` (with `questions.md`, its source, built the same way) is about noticing questions in a live call ([report](../reports/meeting-questions.md)).
- `contracts.html` (with `contracts.md`, its source, built the same way) is about training it on contracts, before and after ([report](../reports/longer-input.md)); its "after" numbers are version 0.5.0.
- `schema.html` (with `schema.md`, its source, built the same way) is about Claude 5.6 replies that miss their JSON schema; `uv run tests/schema_page_check.py` runs the code it prints.
- `hf-dataset/README.md` is the card of our own training data on Hugging Face, https://huggingface.co/datasets/freeideas/DecisionGator-yes-no; `code/publish_hf_dataset.py` builds and uploads it.
- `files-index.html` deploys to `DecisionGator/files/index.html`, so the folder holding the large release bundles shows a pointer to the repository instead of a directory listing.

The release bundles themselves live under `DecisionGator/files/<version>/` on the same server and are not in this repository; see [released/README.md](../released/README.md).

- The news pages under `/news/` are not in this folder: they are built from [../news/](../news/README.md), see News below.

Deploy the pages alone with `uv run code/publish_released.py --site-only` (the web host is `ace@ordinarydata.com` by default; add `--host NAME` if your ssh key is set up under another name), or together with a release using `--version X.Y.Z --site`. Both need SSH access to the web host, and both also rebuild the news pages (below) from what is pushed to GitHub, so push first. The pages are plain HTML with inline CSS and no build step; keep them that way.

Style: when a phrase needs emphasis, SHOUT IT IN CAPS. Bold is barely noticeable and is reserved for the lead-in words of a paragraph or list item.

## News

NewsDesk (github.com/freeideas/NewsDesk) writes short news pieces as Markdown files in [../news/](../news/README.md) and pushes them. They show at <https://DecisionGator.com/news/> (the list, newest first, or a line saying there is nothing yet) and `https://DecisionGator.com/news/<file name without .md>/` (one piece: the headline as the only h1, the date, a line saying it is by the maker, the body, a link to the original story, and a closing box that sends the reader to the home page). Each page has a title, description, canonical address, sharing tags and schema.org data (`CollectionPage` for the list, `NewsArticle` for a piece), and an `index.md` beside it as its Markdown form, linked from its head. The pieces are not ours, so the body is escaped throughout and only http and https links are made ([../code/news_markdown.py](../code/news_markdown.py)).

They are plain files too, built by [../code/news_pages.py](../code/news_pages.py) into `DecisionGator/news/` on the web host, which also rewrites `DecisionGator/sitemap.xml` as this folder's `sitemap.xml` plus the news pages. Visits to them are counted like any other page ([../specs/marketing.md](../specs/marketing.md)).

**How a pushed piece goes live.** On the web host, `~/DecisionGatorNews` is a small checkout of this repository holding only `news/`, `website/sitemap.xml` and the three `code/` files the pages need. Every 5 minutes cron runs [../code/pull_news.py](../code/pull_news.py) in it: it fetches, brings in what is new in `news/`, and rebuilds the pages; a deleted file's page goes the same way. If the new commits change only `news/` or files that checkout does not use, it fast-forwards. If they also change the page code or `sitemap.xml`, it brings in `news/` alone and leaves the rest for the next site deploy, which pulls that checkout and rebuilds. So a piece never waits for a deploy, and page code never goes live without one. The deploy (`publish_released.py --site-only`) makes the checkout the first time it runs. The cron line, for `crontab -e` as `ace` on the web host (each run's line goes to the system journal, read with `journalctl -t decisiongator-news`):

```
*/5 * * * * /home/ace/.local/bin/uv run -q /home/ace/DecisionGatorNews/code/pull_news.py --repo /home/ace/DecisionGatorNews 2>&1 | logger -t decisiongator-news
```

Not installed yet: the owner installs it. Until then a piece goes live at the next site deploy.

The Markdown forms are at `/news/index.md` and `/news/<name>/index.md`; `/news/` and each piece's folder answer with them for `Accept: text/markdown` (rule `@dgmdnews` in [../specs/web-host.md](../specs/web-host.md), part of the rules since the move to contabix).

Checks: `uv run tests/news_check.py` (pages, escaping, pick-up, against temporary folders and git repositories) and `uv run tests/site_check.py` (the live site, `/news/` included).

## Changing how the site looks

Read VidFact's [websites.md](../../VidFact/specs/websites.md) first (github.com/freeideas/VidFact, kept checked out beside this repo). It holds what all our sites have taught us (a 3D scene behind the page, a character that reacts, a page that looks like a real object, the rule that every page stays readable by search engines and AI agents) and tools to call by path:

- `uv run ../../VidFact/tools/web/scroll-record.py ADDRESS OUT_DIR`: screenshots, page weight, speed and errors of any page in a real browser.
- `uv run ../../VidFact/tools/web/design-panel.py --brief "..." A=a.jpg B=b.jpg`: four AI models judge designs, so no person needs a trained eye.
- `npx impeccable detect FILE_OR_ADDRESS`: a free checker for habits that give away an AI-made page.

A lesson learned on this site goes back into that file, so the other sites get it too.
