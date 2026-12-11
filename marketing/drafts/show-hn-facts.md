# Show HN: the facts for the owner to write from

Delete this page when the Show HN is posted; then put the owner's own words in `posted/` and a line in `log.md`.

Hacker News asks that posts be written by a person, not generated (MarkMan `specs/places.md`). So this is not a draft to approve: it is what the owner needs at hand to write it himself, in his own words, and to answer for the first few hours.

## The link

https://DecisionGator.com/try.html?s=hn (the try page; the code `hn` is already in `specs/marketing.md`).

## Title ideas (the owner picks or writes his own; HN titles are plain, under 80 characters)

- Show HN: DecisionGator - yes/no questions about text as a library call, no network
- Show HN: A Jev-like decision model in a .so/.dll, callable from 7 languages
- Show HN: I stopped begging an LLM for JSON and shipped a yes/no library instead

## What the two Show HN posts of this kind that did well had in common

Flide (127 points) and Jevstiller (67) each led with one sharp, measurable claim (HN search, 2026-12-06). Most local Jev-like posts got 1 to 6 points.

## The facts, each with where it is written

- What it is: a library file (`.so`, `.dll`, `.dylib`, or WebAssembly) you put in your program. Text plus a yes/no question in, a probability out. `choose` picks one of your options. (README)
- Languages: Python, Java, JavaScript/TypeScript, C#, C, Rust, Go. Platforms: Linux x64, Windows x64, Apple silicon (Mac build experimental), browsers. (README)
- No network, no account, no API key, no per-call bill, no telemetry. (README)
- Model: 435M-parameter DeBERTa-v3-large with a decision head; 8-bit and 4-bit weights; about 580 MB (browser) to 620 MB (Mac bundle); about 1.5 GB in memory while running. (README)
- Accuracy: 435 of 480 held-out cases right (90.6%), on machine-written tests, not human-reviewed. (`reports/accuracy-v4.1.md`)
- Speed, native: about 115 ms for a short input and 300 ms for 256 tokens, p50 on an M1 Pro. First call is slow (loading). (README)
- Speed, browser: 3.9 to 6.0 s per decision in headless Chromium on the agent's 6-core virtual machine. Not yet timed on a real laptop. The page says "a fraction of a second on a laptop": fix the page or measure before posting.
- The hard part, good for the comments: plain 8-bit dropped accuracy to 56%; mixed 4-bit and 8-bit kept it above 90%; shrank from 872 MB to 578 MB; answers matched across Apple, Intel and WebAssembly except borderline cases. (`reports/accuracy-v4.1.md`) The whole story, readable on its own: https://DecisionGator.com/smaller.html (live 2026-12-11).
- License: Apache-2.0 code; weights derive from an MIT-licensed checkpoint; a training-data caveat from the upstream model card is in `notices/`. (README)
- Not in PyPI or npm yet; install is `uv run code/fetch_released.py` from a clone. (README)
- English only (state it; not checked beyond the README's silence on other languages).

## Say the weak spots first (they will be raised anyway)

1. "600 MB for a yes/no?" Yes; accuracy was chosen over size. A smaller model is possible later.
2. "90.6% on tests you wrote yourselves is not a benchmark." True; say so, and invite hard cases.
3. "An LLM call costs a fraction of a cent and is more accurate." Often true. The case for a library: a decision made a million times a day should not depend on someone else's server, prices or privacy terms, and should return a boolean without begging.

## The cost of a crowd (checked 2026-12-10)

The site's host is a Contabo VPS (4 cores, 8 GB), sold with unlimited traffic, so a crowd costs no money. Its network port is limited (Contabo's current plans: 200 Mbit/s to 1 Gbit/s; this plan's exact speed not checked). A first Run sends 572 MB, so at 200 Mbit/s twenty people pressing Run at once would each wait about eight minutes for the download. Only first Runs cost anything; the browser keeps the model after that.

## When

At a time the owner can answer comments for three or four hours. Weekday mornings US Eastern are the usual advice (believed, not measured).
