# Site redesign: a part, not a partner

A brief for the agent who rebuilds the public pages at https://DecisionGator.com/ and https://DecisionGator.com/try.html. It says what to change, and first why, so that every choice not covered here can be made from the reasons. Written 2026-12-06 by the marketing agent (MarkMan) after the owner said the sites are too plain or do not focus, and asked for each one a beauty upgrade built on one strong idea.

Read before starting: [marketing/core-values.md](marketing/core-values.md) (what DecisionGator believes), [marketing/README.md](marketing/README.md) (who it is for, the argument, the job-search goal), [specs/marketing.md](specs/marketing.md) (how visits and steps are counted), `MarkMan/specs/principles.md` (the three ideas every page is tested against) and `MarkMan/specs/site.md` (what every product site must do for people, search engines and AI agents; this brief does not repeat it). The pages are plain HTML with inline CSS and no build step, in `website/`: `index.html`, `try.html`, `llms.txt`, `robots.txt`, `sitemap.xml`, `begging.jpg`, `files-index.html` ([website/README.md](website/README.md)). They deploy with `uv run code/publish_released.py --site-only`, which copies only the files named in `SITE_PAGES` in `code/publish_released.py`. The web server's rules (headers, caching) are not in this repository: they are the `@dgdomain` block of `/etc/caddy/Caddyfile` on the web host, recorded in [specs/web-host.md](specs/web-host.md).

How the facts below were checked: the live pages fetched with `curl` on 2026-12-06 and compared byte for byte with `website/` (identical); response headers read with `curl -I`; the release folder listed over SSH; the visit report and GitHub's traffic counts run today; claims checked against the README, `reports/accuracy-v4.1.md`, `WRONG-ANSWER.md`, `web/README.md` and `web/src/worker.js`; screenshots at desktop and phone width.

## Why we are doing this

**Nobody is coming yet, so the page must be ready before anyone is sent.** Counting started today (2026-12-06). The report for its first day: 17 visitors, 19 page views, all of them to `/`, all `(direct)`, none to the try page, no model loads, no downloads; 1 page fetched by an AI reader (ClaudeBot). GitHub, last 14 days: 0 page views, 90 clones by 78 cloners (machines, not people), no referring sites, 4 stars (one is the owner's own). The plan in `marketing/README.md` sends Show HN, r/LocalLLaMA and the public lists of decision models here. Each will send a crowd once. The page has to turn that crowd into runs, downloads and stars before the posts go out.

**The words are the best of any of the owner's sites, and the page around them does nothing.** The begging-for-JSON prompt, "Now you can.", "A software component. Not an AI.", the regex comparison and "What if it gives a wrong answer? GREAT!" are funny, exact and his. Keep them. But the page is one column of serif text with no picture and no way to act: the first screen (desktop and phone) holds the name, "Your software probably needs this.", two paragraphs and the top of the begging prompt. There is no button until the very bottom, where "Get it on GitHub" and "Try it in your browser" finally appear. The begging picture (`begging.jpg`, the funniest thing the project owns) is only the sharing image; it is not on the page.

**It starts from the product, and our rule is to start from a belief.** Principle 3. The belief in `core-values.md` is "AI should be a part, not a partner." A stranger can love or hate that in one second. The page never says it. It says "Not an AI", which is close, and which the README contradicts in its own heading ("A Jev-like local AI inside a single .dll or .so").

**It does not say who the visitor becomes.** Principle 1. The sentence is already written in `marketing/README.md`: the programmer who ships the smart feature this week without asking anyone for an API key, a budget, or permission to send customers' words to another company. The page talks to that person only by implication.

**The strongest proof is hidden behind a link, and the link is a cost risk.** The try page runs the real component on the visitor's own CPU. It is the one thing no rival's landing page can do, and it is a link at the bottom. Worse, it starts downloading the whole model the moment it opens, before anyone presses Run, and the server tells the browser to keep nothing. Detail in the blocker below.

**The readers are programmers, and more and more the AI coding agents that pick a library for them.** An agent asked "how do I tell if a message is asking for an appointment, without an API?" reads fast, runs no scripts, and wants install commands, function signatures, limits, accuracy with a date, and the license. The page has some of this scattered through prose; there is no facts page, no structured data, no Markdown form, and the `h1` is just "DecisionGator" and an emoji, with no words anyone would search for.

**Some words on the live page are wrong.** "The training recipe runs on an ordinary laptop... No GPU" is false: retraining needs a paid Colab A100 or an NVIDIA GPU of 40 GB or more (`WRONG-ANSWER.md`). "A decision takes about half a second on a laptop CPU" is the browser figure; native calls take about 115 ms (short input) to 300 ms (256 tokens) on an M1 Pro (`reports/accuracy-v4.1.md`). The language tabs leave out Go, which the README lists. The comparison table leaves out Laya, the free local rival that DecisionGator beat in its own test (90.6% against 69%, `reports/laya-comparison.md`). An agent that checks one claim and finds it false trusts none.

**It is also the owner's best proof of skill, and the trail to him is weak.** He is looking for an AI engineer job; his portfolio, https://freeideas.com/resume/, already features DecisionGator (checked today). The page credits "a project of Ordinary Data" first, and its resume link goes to `ordinarydata.com/resume/`, which forwards. A hiring reader should meet the maker by name, with the engineering story one click away.

## The blocker: the demo costs about 600 MB per visit

State this plainly to the owner; fixing it is part of this work, and nothing should point a crowd at the demo until it is done.

- **Done 2026-12-09 on the present try page** (parts 1 and 2 of the fix below, and the counting change): nothing large loads before Run, `/sw.js` keeps the files, a phone is told the run is made for a desktop, and `tests/try_page_check.py` checks it in a browser. Still open here: the recorded answers and part 3. A rebuilt page must keep what is done.
- **What happened before.** `try.html` called the component at page load to warm it up. The browser fetches four weight files (146 + 143 + 143 + 143 MB = 574 MB, listed over SSH today) plus about 24 MB of runtime, tokenizer and model graph: about 600 MB, on every visit, whether or not the visitor presses Run. The server sends `Cache-Control: no-store` for everything on the site (checked with `curl -I`), and the component's own loader fetches with `cache: 'no-store'` (`web/src/worker.js`, line 7), so a second visit downloads it all again. A post that brings 1,000 people to the try page sends about 600 GB. The web host's monthly transfer allowance is not known to us; find it before any campaign.
- **Why the obvious fixes are not enough.** Changing the server header alone does nothing while the loader asks for `no-store`. The release ships an example service worker (`files/0.4.1/web/service-worker.js`) that keeps the files in the browser's Cache Storage, but it lives under `/files/0.4.1/web/`, so a page at `/` is outside its reach.
- **The fix, three parts.** (1) Nothing large loads until the visitor asks: the demo shows a button, "Run it live on your machine (about 600 MB, downloaded once)", and only that press starts the download. (2) A small service worker at the site root (say `/sw.js`, registered on that press) keeps every file under `/files/<version>/web/` in Cache Storage. Those paths carry the version number and never change, so they can be kept forever and dropped when the page names a new version; pages and everything else stay uncached, as now. Cache Storage ignores the `no-store` header, so neither the loader nor the server must change; adapt the release's own service worker rather than writing a new one. (3) On the server, send `Cache-Control: public, max-age=31536000, immutable` for `/files/*/web/*` only, for browsers that skip the service worker; it only helps once the loader stops saying `no-store`, which is a component change for the owner to decide (default: leave the loader alone).
- **What the visitor sees before pressing.** Recorded answers, so the first screen proves something at once at no cost: four or five pairs of text and question with the answer and probability that version 0.4.1 really gave, run once at build time with the native library and written into the page, labelled "Recorded from version 0.4.1 on <date>. Press Run to check it yourself." Never invent or round an answer.
- **Phones.** Browser support is tested on desktop only, and a running component holds about 1.5 GB (`web/README.md`, `reports/accuracy-v4.1.md`). On a phone, show the recorded answers and say the live run is for a desktop browser; do not offer the 600 MB download there by default.
- **Counting changes with it.** Today the `model` step means the page opened; after the fix it means a visitor asked for the live demo, and with the service worker it counts first loads only. Write that change down in `specs/marketing.md` on the day it goes live.

## What the page must do

One offer, said in the first screen: **put it in your program today.** It is free (Apache-2.0); there is no price. The steps that count, in order of how much they mean: a live run of the demo, a download of a bundle, a star on GitHub. Everything else on the page either proves the offer or answers a doubt about it.

The one idea of the design, in two words: **A part.** From the belief, "a part, not a partner." The look that carries it is the datasheet: the plain, ruled, one-page sheet that comes with an electronic component, with a part number, a pinout, the ratings, the limits and the ordering information. It says what the README says in words ("the same way your grandfather used software components", "boring is a compliment"), it is the opposite of every glowing AI landing page, and it is exactly the shape an AI agent wants to read. The jokes stay; they now sit on a sheet that looks like it was printed for an engineer.

## The page, top to bottom

Words below are drafts for the owner to sharpen. Keep his voice: blunt, funny, CAPS for emphasis (the style rule in `website/README.md`), bold only for lead-in words.

1. **Top bar.** The name with the gator, and links: Try it, Install, Compare, Facts, GitHub. Plain text, no menu button.

2. **First screen: the belief, the person, the offer, the proof.**
   - The part label, small, in monospace above the headline, like the top line of a datasheet: "DG-0.4.1 | YES/NO DECISION COMPONENT | APACHE-2.0 | OFFLINE".
   - Headline, from the belief (draft): "AI should be a part. Not a partner."
   - The plain `h1` right under it, in words people type (draft): "DecisionGator: an offline library that answers yes/no questions about text. One function call, any language, no API key."
   - Who you become, one line (draft): "Ship the smart feature this week. No API key, no budget meeting, nobody else's server reading your users' words."
   - The proof, the demo box: a text field ("Any chance I could come in next Tuesday?"), a question field ("Is this person asking for an appointment?"), and the answer shown as a return value, `True  (p = 0.97)`, in the green the page already uses. The recorded examples rotate on a press of "Another example". The one main button: "Run it live on your machine". Under it, small: "About 600 MB, downloaded once and kept by your browser. Nothing you type leaves this page." (Use the real probability from the recorded run, not 0.97.)
   - The offer, beside or under the demo, as ordering information (draft heading "Put it in your program today."), with a copy button:
     ```text
     git clone https://github.com/CarlFreeAiEngineer/DecisionGator.git
     cd DecisionGator
     uv run code/fetch_released.py --only python --only macos-arm64
     uv add released/python/decisiongator-0.4.1-py3-none-macosx_14_0_arm64.whl
     ```
     That is four commands, not three: the README's "three commands" leaves out the install line. Say four, or make `fetch_released.py` install the package too. A tab per language (Python, Java, Node, C#, C, Rust, Go, browser) changes the last two lines. One small link under it: "Star it on GitHub" (counted, see below).

3. **The begging.** Keep the current opening almost word for word ("You're building an application. A user types...", the POTENTIALLY PRIVATE paragraph, the prompt that ends "I'm begging you."), with `begging.jpg` beside the prompt at last. Then "Now you can." in the big rust type, and the Python block with `# True` and `# "sales"`. Small touch with a point: as "Now you can." scrolls into view, the eleven-line prompt is struck through and the two-line call stands next to it. Nothing else on the page needs to move.

4. **The pinout.** Heading (draft) "The whole interface." The functions as a datasheet pin table, one row each: `is_yes(text, question, criteria=None, *, threshold=0.5) -> bool`, `is_yes_p(...) -> float`, `choose(text, question, options, criteria=None, *, threshold=0.0) -> int | None`, `choose_p(...) -> [(index, p)]`, with the same names in Java, JavaScript, C#, C and Go in the language tabs (the current tab set, plus Go). Keep "That's it. That's the whole product." Errors are raised, never disguised as "no": say it here.

5. **A software component. Not an AI.** Keep the section and the "No Ollama. No llama.cpp..." line. Keep "It's like a regex library" with its two-line code block and "Which, for human language input, is TODAY." Keep "The other half of the brain" but shorten it to two paragraphs; it is the most quotable idea on the page and should be easy to lift.

6. **Ratings and limits** (the datasheet's characteristics table; weak spots first, as `core-values.md` says). Every number with its source and date, and these must match `/facts`:
   - Accuracy: 435 of 480 held-out yes/no cases right (90.6%), 18 of 20 multiple-choice; version 0.4.1, report dated 2026-09-26. All test data synthetic and machine-written; no independent human-reviewed benchmark yet. Weakest family: arithmetic and exact numeric boundaries (70%).
   - Speed: about 115 ms (short input) to 300 ms (256 tokens) per call after the first, M1 Pro, native; about 150 to 400 ms in a browser with cross-origin isolation. The first call loads the model and is slow.
   - Size: about 620 MB on disk (Mac bundle), about 580 MB in the browser, about 1.5 GB of memory while running.
   - Limits: English only; 256 tokens of input per call (about 200 words); Apple silicon Macs, Windows x64, Linux x64, desktop browsers; not yet on PyPI, npm or Hugging Face; phones untested.
   - License: Apache-2.0 code; weights derived from MIT-licensed DeBERTa-v3-large; notices in `notices/`.

7. **The argument.** Heading (draft) "Isn't an LLM API cheaper and better?" Their case first, at full strength, in his words (draft): "Yes, probably, for a lot of jobs. A call costs a fraction of a cent, the big models are more accurate on hard cases, they get better every month without you lifting a finger, and your time costs more than the bill." Then ours (draft): "But a decision your program makes a million times a day is a DEPENDENCY. On their prices, their terms, their servers and their mood. Cheaper is not the same as yours. Nobody runs a regex server." Then the smaller fight, answered in one line: "90.6% on tests you wrote yourselves?" ("Fair. Send us a real case it gets wrong. That is literally how it gets better."). Do not soften either side. (The owner dropped a second one, "600 MB for a yes/no?", on 2026-12-08: the page states the size as a fact and gives no opinion on it, because some readers will find it small and others large.)

8. **How it compares.** The current table, corrected: add Laya (from the README), keep the License column, keep "Numbers come from each project's own published material as of September 2026", and add the date each row was last checked. Keep the paragraph per rival but shorten each to two sentences; Needle's license and telemetry facts stay.

9. **What if it gives a wrong answer? GREAT!** Keep the heading and the joke. Fix the facts: one line in `data/corrections.jsonl`, then retrain in half an hour on a paid Colab A100 (or your own NVIDIA GPU of 40 GB or more), then send the line back in a pull request. Writing the example needs no GPU; retraining does. "Open weights. Open training data. Open recipes." stays.

10. **Close.** The ordering information again, same commands, same tabs, and the Run button again. A programmer who read this far is the one most likely to clone it.

11. **The maker.** A real section, not only footer text (draft): "Made by Carl Free, who trains small, specialized language models. Shrinking this model from 872 MB to 578 MB without losing its accuracy was the fun part. Hiring an AI engineer? See my work." with the link straight to https://freeideas.com/resume/ (not the `ordinarydata.com` forward), his GitHub, and the contact address already on the page. "A project of Ordinary Data" moves to the footer.

The try page (`try.html`) stays as the full editor for people who want to write code against the component, with the same lazy loading and service worker, and links back to the ordering information.

## Look and feel

- **One strong idea, carried everywhere: the datasheet.** Ruled tables with small capital headings, the part label in monospace, the functions laid out as a pinout, the limits as a ratings table, the install commands as ordering information. Paper and ink in light mode, the current dark brown in dark mode; keep both.
- **Rust means one thing: the button to press.** Today the rust accent is also links, keywords in code, "Now you can." and "GREAT!". Keep it for the Run button and the two big shouted lines; links go dark and underlined; code keywords go to a quieter colour.
- **Green means one thing: an answer.** `True`, `"sales"` and the demo's result. The return value is the hero of the page.
- **The picture earns its place.** `begging.jpg` beside the begging prompt, at a size that loads fast (it is 265 KB now; a sized copy for the page, the full one for sharing). No stock art, no robots, no glowing brains.
- **Small touches with a point.** The prompt struck through by the function call; the demo's answer typed out like a return value; a copy button that says "Copied" on the install block. Nothing else moves.
- **Fast and plain underneath.** No outside fonts, scripts or trackers: the page promises that nothing leaves the visitor's machine, and that must stay true of the page itself. With scripts off, the recorded answers, the commands and every fact are still there; only the live Run needs scripts.
- **Phone first for reading, desktop for running.** Most people will reach the page from a post, often on a phone. The phone gets the belief, the recorded answers, the commands to send to themselves, and "Run it live" replaced by "Run it on your computer later" (a link they can copy). A headless screenshot at 390 pixels wide showed text cut off at the right edge of the current page; this may be the headless browser's minimum window width, so check it in a real phone or device emulation before and after.

## Found by search engines, and sold to AI agents

**Done 2026-12-07, ahead of the redesign:** structured data (`SoftwareApplication` and `SoftwareSourceCode`) in the head of `index.html`; the facts page `facts.html` with `facts.md`; `index.md`; both Markdown forms linked from the page head and served for `Accept: text/markdown` (Caddy rule in `@dgdomain`, file before the change `/etc/caddy/Caddyfile.before-decisiongator-markdown-2026-12-07`); `llms.txt` and `sitemap.xml` list the facts page. Still to do here: `FAQPage`, the question pages, the facts page in the top bar and footer, the `llms.txt` speed figures, `/go/` in `robots.txt`. When the redesign changes the words, rebuild these from the new ones.

Follow all of `MarkMan/specs/site.md`, including its checks. Why it matters here: in its first counted day the site got no search visitors and one AI reader fetch, and GitHub shows no referring sites at all. Yet programmers ask search engines and assistants exactly the questions this answers, every day, and a coding agent choosing a library for someone is the reader most likely to act on what it reads. What is particular to DecisionGator:

- **The plain `h1`** given above, and a `<title>` and description that name the job: "DecisionGator: offline yes/no text decisions in one function call (Python, Java, JS, C#, C, Rust, Go)".
- **Question pages,** one each, answer in the first sentence, then detail, then the ordering information: "How do I get a yes/no answer from an LLM without begging for JSON?"; "How do I classify text offline in Java, C# or Node without Python?"; "Regex or AI for detecting what a user is asking for?"; "Is there a free, local alternative to Jev?" (honest: Laya and DecisionGator, with the test); "LLM API or a local library for yes/no decisions?" (the argument, both sides); "Why is DecisionGator 600 MB, and can it be smaller?".
- **Structured data:** `SoftwareApplication` (applicationCategory `DeveloperApplication`; operatingSystem macOS on Apple silicon, Windows x64, Linux x64, desktop web browsers; `offers` price 0 USD; license Apache-2.0; `softwareVersion` 0.4.1; `author` a `Person`, Carl Free, with `url` https://freeideas.com/resume/ and `sameAs` his GitHub) plus `SoftwareSourceCode` (codeRepository the GitHub address, programmingLanguage the seven languages); `FAQPage` for the argument and the question pages. It must say exactly what the visible page says.
- **The facts page for agents** (`/facts`, linked from `llms.txt`, the top bar and the footer), plain sentences each true on its own: what it does (a yes/no answer or a pick from a list, with a probability) and does not do (no generation, no chat, English only, 256 tokens); the install commands per language, in order, with addresses; the function signatures in every language; the ratings and limits table above with dates and sources; who should not use it (needs above 90% on numeric reasoning, phones, non-English text, cannot ship 600 MB); the license; privacy in one line (nothing leaves the process; no telemetry); how to report a wrong answer; the maker and contact; the date last checked.
- **What an agent can use directly:** the library itself. Say so on the facts page with a complete working example per language that an agent can paste into a project. The biggest gain for agents is a registry install: an agent expects `uv add decisiongator` or `npm install decisiongator`, and both names are free today (marketing README). PyPI limits file size by default (believed 100 MB; a larger limit is requested per project), so publishing needs a check and possibly a request; npm and Hugging Face to be checked the same way. That is the owner's call and not part of the page work, but the facts page should say "not yet in package registries" until it is done.
- **Every page also as Markdown:** `index.md`, `facts.md` and the question pages' `.md` beside the HTML, each linked with `<link rel="alternate" type="text/markdown">`. Serving it for `Accept: text/markdown` needs a Caddy rule; the `.md` files alone are enough to start.
- **`llms.txt`** exists and is good; bring it into line with the new words, add `/facts`, the question pages and the four-command install, and fix "about 100 to 300 milliseconds" to the measured figures with their source. **`robots.txt`** allows everyone and disallows `/files/` (the large bundles); keep that, and add `/go/`. **`sitemap.xml`** lists two pages with no dates; add every new page with its last-changed date.
- **Ask the question:** before going live and 30 days after, ask ChatGPT, Claude and Perplexity "how can my program decide if a message is asking for an appointment, without calling an API?" and "is there an open-source alternative to Jev?", and record whether DecisionGator is named. Keep the questions in `marketing/README.md`.

## Words

- Plain language, short sentences, his voice. No em dashes or en dashes; the current page has none, keep it so.
- Every number on the page has a source and a date, and matches `/facts`, the README and `llms.txt`. Fix the three wrong claims above in the README too where they appear.
- One name for the thing: "library" or "component", not "AI" (the README's "A Jev-like local AI" heading should change to match; that is the owner's call).
- Keep the gator. It is the brand's one personality mark and it shows up in "GREAT! 🐊".

## How we will know it worked

- **Before** (first counted day, 2026-12-06, owner's visits left out): 17 visitors, 19 page views, all to `/`, all `(direct)`; try page 0; `model` 0; `download` 0; AI reader fetches 1 (ClaudeBot). GitHub, 14 days to 2026-12-06: 0 views, 0 referring sites, 4 stars, 0 forks. Read a full week of the log before the new page goes live, so the "before" is more than one day.
- **Add three steps** (Caddy rules plus patterns in the `visitlog-decisiongator` service, as `specs/marketing.md` describes): `run` when a visitor presses Run, live or recorded (the page fetches `/go/run`, answered with 204); `github` for clicks through `/go/github` (a 302 to the repository); `copy` when the install block is copied (`/go/copy`, 204). Keep `/go/` in `robots.txt` as disallowed.
- **What we expect:** at least 1 in 4 visitors presses Run (recorded or live); at least 1 in 10 asks for the live run; the first downloads tied to a source; the first 100 try-page runs and 25 stranger stars (the first goal in `marketing/README.md`) after Show HN.
- **Write it down:** a row in the campaign table in `marketing/README.md` the day it goes live, the real numbers 30 days later. Do not change the page again in those 30 days except to fix a fault.
- Show HN, r/LocalLLaMA and the list entries go out after the new page and the caching fix are live, not before.

## How to build and ship it

1. Build `website/index.html` and `website/try.html` in place (plain HTML, inline CSS, no build step, as `website/README.md` requires). Add `website/facts.html`, the question pages, the `.md` forms, `sw.js` and a sized copy of the begging picture.
2. Produce the recorded answers with the native 0.4.1 library (a small script in `code/`, run once; write its output into the page and keep the script so the answers can be remade for each release).
3. Add every new file to `SITE_PAGES` in `code/publish_released.py`, or it will not be deployed.
4. Server: add the `/files/*/web/*` cache header, the `/go/` rules, and the new step patterns, keeping a dated copy of the Caddyfile as was done on 2026-12-06. Record each change in `specs/marketing.md` and `website/README.md`.
5. Check: everything in `MarkMan/specs/site.md` "Checks before a redesign ships"; open the demo twice in one browser and confirm with the network panel that the second visit downloads nothing large; confirm opening the page without pressing Run fetches no weights; phone width and desktop width, light and dark, scripts on and off.
6. Show the owner screenshots at both widths. He approves the words and the look before it is deployed.
7. Deploy with `uv run code/publish_released.py --site-only`, open the live page with `?s=own`, press every button, and confirm each step lands in the report.
8. Keep the old pages in git history only.

## For the owner to decide

Defaults are given so the work is not held up.

- **The headline.** Default: "AI should be a part. Not a partner." Others: "Stop begging your AI for JSON." / "Your software probably needs this." (the current line, kept as the sub-line) / "A boolean should not need a subscription."
- **The main button.** Default: "Run it live on your machine", because a stranger will not clone 600 MB before seeing it work, and a run is the step we can count. The other way: lead with the install commands and "Star on GitHub", and keep the live run lower down.
- **The caching fix.** Default: lazy load plus a root service worker, no change to the component. Also changing `web/src/worker.js` to stop asking for `no-store` would let ordinary browser caching help, at the cost of a component release.
- **Registries.** Default: the page says "not yet in package registries". Publishing to PyPI and npm (size limits to check first) is the largest single gain for AI coding agents.
- **"Not an AI".** Default: keep it as a section heading; change the README's "A Jev-like local AI" heading so the two agree.
- **Maker line.** Default: the "Hiring an AI engineer? See my work." line, linked to https://freeideas.com/resume/. Say if you would rather keep the job search off this page.
