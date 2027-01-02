# marketing/: the plan, what has been tried, and what it taught

How to market a product is in `MarkMan/specs/method.md`; the rules every campaign follows (measure first, honest and in the open, few real accounts, spend small) are in `MarkMan/README.md`. Lessons about DecisionGator itself stay on this page; lessons that would help any product go to `MarkMan/specs/lessons.md`.

**Nothing is sent or posted without the owner's approval.** Agents draft; the owner approves; then the words move from `drafts/` to `posted/` and get a line in [log.md](log.md) the same day.

**Who it lets you be:** because of DecisionGator, you are the programmer who ships the smart feature on Tuesday without asking anyone for an API key, a budget, or permission to send customers' words to another company.

**The outcome (in the buyer's words):** "The customer's message came in, my code knew it was a booking request, and I never sent their words anywhere or paid for it."

**Features and what they do for you:**

- One library file, seven languages: you add it to the program you already have, in the language you already use, with no Python service beside it.
- No network, no account, no API key: customers' words never leave your machine, and nobody can raise your price or switch you off.
- A probability, not prose: you get a true or false back, never a paragraph to parse or JSON to beg for.
- Open training data and recipes: when it gets one wrong, you add an example and retrain, instead of filing a ticket.
- Runs in the browser too: you can try it on your own text in a minute before deciding anything.

**The path, one step at a time:** a list entry, a forum post or a search result -> the try page (`/try.html`): press Run on your own sentence and see the answer on your own computer (the free quick win) -> star or clone on GitHub -> `fetch_released.py` and the one example in your language.

## Pages here

| Page                             | What it holds                                          |
| -------------------------------- | ------------------------------------------------------ |
| [core-values.md](core-values.md) | What DecisionGator believes (draft for the owner)      |
| [log.md](log.md)                 | Every post made and message sent, newest first         |
| [ideas.md](ideas.md)             | Places found by research, not yet tried                |
| [reddit.md](reddit.md)           | Our Reddit account and 12 communities' rules           |
| [stars.md](stars.md)             | The plan to earn GitHub stars honestly (working page)  |
| [listening.md](listening.md)     | People who say they have the problem, and searches     |

## The experiment now

Set 2026-12-08; read on 2027-01-05. This product's own agent runs it daily ([how](../../FrontDesk/specs/agent.md)). Written before it began, so a miss cannot be reread as a hit.

- **Guess:** Nobody knows it exists.
- **Action:** Fix the try page (it sends 572 MB to every visitor), then one Show HN post.
- **Counted:** GitHub stars from strangers; try-page runs.
- **It worked if:** 25 stars and 100 try-page runs.
- **Needs the owner:** His yes on the post.
- **Spending limit:** $100 a month, and nothing is spent without the owner's yes.

**The action cannot run as written (note, 2026-12-13).** The owner said no to the Show HN on 2026-12-12 (he writes no posts by hand; Hacker News is on hold for every product). Guess, count, pass mark and stop date stay as they are. The action in its place, all at once rather than one by one: entries in public lists of tools (seven pull requests so far, more each run), the model page on Hugging Face, the Console.dev email, and posts in the Reddit communities whose rules let a maker show an open-source library, written by the agent and posted from DecisionGator's own Reddit account after the owner's yes.

**Java waits for a sign that somebody wants it (MarkMan, 2026-12-31, request 40).** No adapter for LangChain4j or Spring AI, and no Maven, until one person asks for Java, or npm or NuGet shows 50 downloads in 14 days that are not ours (our own tests and the mirrors do not count). Do not ask again before one of the two happens. Until then the time goes to people: answer those who describe a yes-or-no or choice problem DecisionGator solves, and find out from anyone who has tried 0.5 what they used it on.

## Daily run: status (2027-01-02)

- **Done today:** Answered a programmer in r/LLMDevs who compares models for telling a voicemail greeting from a person: [the reply](https://www.reddit.com/r/LLMDevs/comments/1yyv1uw/gpt41_beat_a_small_classifier_93_to_90_at/19v1fgl5o5bvn/). We tried DecisionGator on that job first, and it is bad at it: 76 of 120 made-up call openings right, and no cutoff helps ([report](../reports/voicemail-greetings.md)). The reply says so, and `USE-CASES.md` now warns against it. Nobody pressed Run on the try page; the one Run counted was a program. The prompt-injection post is closed as a miss: 9 comments, but 3 visits where 20 were hoped for.
- **Waiting on the owner:** 1. Request 39: try the free Microsoft account for DecisionGator once more, from the other phone, or send the email address of a personal Microsoft account you already have and let us use. C# already installs from our site, but nuget.org is where C# programmers search. 2. Nothing to do yet: once 39 is answered, a request will come for one tap on your iPhone, to sign in to Google for the DecisionBench run.
- **Next run:** People first (MarkMan, 40): see whether our answers in r/LLMDevs of [01-01](https://www.reddit.com/r/LLMDevs/comments/1yya0fq/document_classification_and_extraction_at_scale/19uzn4fqmi4hx/) and [01-02](https://www.reddit.com/r/LLMDevs/comments/1yyv1uw/gpt41_beat_a_small_classifier_93_to_90_at/19v1fgl5o5bvn/) are still up and answer what came back; answer anyone else who describes a yes-or-no or choice problem we solve, and look for anyone who has tried 0.5, to ask what they used it on. Close the campaign rows that end on 01-03 (release wheels), 01-04 (rafska) and 01-05 to 01-07, and on 01-05 read the experiment: write the verdict and the next one. Read [the offer to the sample collection](https://github.com/luisquintanilla/dotnet-decision-samples/issues/3) and answer the same day; on a yes, send the pull request. When 39 is done (if he names an account of his own instead, use that; if it failed again, do not ask a third time: our own site stays the source): publish both C# packages on nuget.org ([how](../specs/nuget.md#publishing-on-nugetorg)). When 39 is answered either way: ask with `--kind phone` for the Google tap, and only after his Send type the password; then DecisionBench ([how](../specs/decision-bench.md)), expect about 54%, a middle place. While signed in, also sign in Colab's command-line tool (`colab usage`, installed 12-30), which may keep its own sign-in, so that the browser's no longer matters. Firefox 155 does not answer offline after a reload: cause unknown ([detail](../web/README.md)). Not at 0.5.0: the one-file Windows library, and the retraining script's default recipe. npm: before the next release somebody must add a passkey to the account ([why](../specs/npm.md#publishing)). npm: 360 on 12-28 and 213 on 12-29 are release days (mirrors); 24 on 12-30, the first ordinary day, is not yet a sign of people. Judge only the days from 12-30 on. No new pages or list entries; no Node-RED or n8n (Java has its own rule, above) until npm or NuGet shows 50 downloads in 14 days beyond our own tests and the mirrors; one Reddit answer or post only on a day somebody has the problem (the [r/voiceagents post](drafts/2026-12-27-voiceagents-questions-post.md) waits for such a day). Serve first anyone CarlFree brings. Emptying the Trash is part of the one disk question the owner already has from GodModeReader, so do not ask it again.

## Where it stands (2026-12-28)

### Scorecard (30 days to 2026-12-28, MarkMan's lead run)

| Measure | Number |
|---|---|
| First goal | 25 stars from strangers and the first 100 try-page runs |
| Reached | 1 star from a stranger; 0 runs by a person |
| Visitors, all | 180, most with no known source |
| Came by a link we placed | about 5, from Hugging Face; 3 more by an email of CarlFree's (`o09`), probably link checkers |
| Came from search | 5 |
| Steps | `download` 20 and `model` 1, none known to be a person |
| GitHub | 25 page views by 11 people in 14 days |
| Sent or posted | 15 entries in lists and model sites (8 accepted), 7 pages, 3 Reddit posts |
| Answers | 5 comments on one Reddit post; one person on LinkedIn, through CarlFree, who said he would try it |
| Money | nothing is for sale |
| Waiting on the owner | nothing |

**Reading:** The plan was done, and more than done, and it brought nobody who pressed Run. The experiment read on 2027-01-05 will miss. The only person who said he would try it came through the owner's own LinkedIn.

**Decision:** Stop pages and list entries. What is left is small: release 0.5, NuGet, DecisionBench (requests 35 and 36). It earns nothing itself; its worth is as proof of skill in the owner's job search, so a public score and an easy install count for more than visitors do.

### Detail

Every line below was checked today, and says how.

- **The product works and is free.** Version 0.4.1 is the latest release: Python, Java, JavaScript, C#, C, Rust and Go on Apple silicon Macs, Windows x64 and Linux x64, plus a browser build (the project's `README.md`). License Apache-2.0 (`LICENSE`). 435 of 480 held-out yes/no test cases right (90.6%), on synthetic, machine-written tests; no human-reviewed benchmark yet (`reports/accuracy-v4.1.md`). A candidate 0.4.2 that routes short option labels better is trained but not released (`reports/v4.2/README.md`).
- **GitHub, last 14 days** (read with `gh api .../traffic/...` using the CarlFreeAiEngineer account; the default `freeideas` account gets "Must have push access"): **0 page views**, 90 clones by 78 cloners, no referring sites. Clones with no views means the clones are machines (the owner's own fetches, build checks, mirrors and crawlers), not people reading the page. In plain terms: nobody is visiting.
- **Stars: 4**, forks 0. One star is the owner's own `freeideas` account; two came on 2026-10-05 from accounts whose names end in "upland" (perhaps people the owner knows); one from a stranger on 2026-09-28. So, at most one or two stars from strangers in ten weeks.
- **Visits, try-page loads and downloads are counted since 2026-12-06.** Caddy now writes a short-lived access log for decisiongator.com only, and every five minutes MarkMan's `visitlog.py` reads it: page views with their source code (`?s=hn`, ...), the try page, `model` (the try page started loading the model) and `download` (a native bundle fetched). Tested end to end the same day with test rows, then those rows were removed. Steps, codes and the report command: [specs/marketing.md](../specs/marketing.md). Not counted: Run presses on the try page, and downloads from the old sslip.io address. There are no GitHub Releases, so GitHub counts no downloads.
- **Not in any package registry.** The names `decisiongator` are free on PyPI and npm (both answer 404), and nothing is on Hugging Face under the name. The README says registry publication "comes later".
- **Never posted anywhere.** Hacker News search (hn.algolia.com) finds nothing under the name. The project is in none of the four public lists of Jev-like decision models checked today, though rivals are (see [ideas.md](ideas.md)).
- **The address is fixed (2026-12-06).** DecisionGator.com is registered at Cloudflare ($11.17 a year) and serves the site: https://DecisionGator.com/ and https://DecisionGator.com/try.html. The two pages at the old `62-84-178-253.sslip.io` address forward to it; the old `files/` address still serves for older copies of the download script. Every link in the repository, the GitHub homepage link and the resume site now use the new name. The pages carry sharing tags (a pasted link shows the title, a summary and the begging picture), and the site has `robots.txt`, `sitemap.xml` and `llms.txt`. Still open: the try page sends 572 MB on every visit, and the site has no page for search engines beyond the two.
- **The try page's cost is fixed (2026-12-09).** Nothing large is sent until a visitor presses Run, and the browser then keeps the model, so a second visit costs nothing (checked in Chromium with `tests/try_page_check.py`, locally and on the live site; not yet checked in Firefox or Safari). A first Run still sends 572 MB, so 1,000 visitors who all press Run would still send half a terabyte; the web host's monthly transfer allowance is still not known. Run presses are now counted (step `run`). Before the fix: it loaded the 572 MB browser bundle on every visit (the server sends `Cache-Control: no-store`, checked today with `curl -I`; the `released/web` folder is 572 MB). A Show HN post that brings 1,000 visitors would send about half a terabyte. Check the server's monthly transfer allowance before any campaign points at the try page, and consider letting browsers keep the weights.
- **Sharing tags are in place** (since 2026-12-06; an older line here said they were missing).

## Who it is for

**The product in plain words:** a library file you put inside your own program. You give it some text and a question in plain English ("Is this person asking for an appointment?"), and it answers yes or no, or picks one option from your list, with a probability. It runs on the computer's own processor, needs no network, no account and no API key, and nobody is billed per call. A wrong answer can be fixed by adding an example and retraining, with open training data and recipes.

**The pitch in one line:** "Ask yes/no questions about text with one function call, from any language, on your own machine: no API key, no network, no begging for JSON."

**Who it lets you be** (first draft, the owner to sharpen): because of DecisionGator, you are the programmer who ships the smart feature on Tuesday without asking anyone for an API key, a budget, or permission to send customers' words to another company.

**What people will argue over:** should a yes/no decision about text be a call to a large language model, or an ordinary library? The other side is strong: an LLM API call costs a fraction of a cent, it is more accurate on hard cases, it improves every month without you doing anything, and your time is worth more than the bill; a 600 MB library that is right about 9 times in 10 on synthetic tests is a step backwards. Our side: a decision your program makes a million times a day should not depend on someone else's server, price list, privacy terms or mood, and it should not need begging to return a boolean. A regular expression library does not need a network. Make their case well, then say ours. Two smaller arguments that will come up, so answer them in the open: "600 MB for a yes/no?" and "90.6% on tests you wrote yourselves is not a benchmark."

**What we believe:** [core-values.md](core-values.md). Every message starts from a belief there; what the product does comes second, as proof.

**The people, in order:**

1. **Programmers already following the Jev wave.** Since TypeSafe AI's Jev (a hosted model that answers typed decisions) launched in September 2026, Hacker News has run story after story about local, Jev-like models, several over 400 points (HN search, 2026-12-06). These people already want what DecisionGator is, they read the lists of such models, and they can act at once: open the try page, star, clone. What sets DecisionGator apart for them: a library file usable from seven languages, not a Python package or a separate server.
2. **Programmers outside Python** (Java, C#, Go, Node shops) who need to sort text and cannot add a Python service or a GPU to their stack. Almost every rival is Python-first; this is where DecisionGator has the least competition (from the comparison table in the project's README).
3. **Teams whose text may not leave the building** (health, legal, finance, government work). The strongest need, but the slowest to act: they will want the accuracy story, the license and the size settled first.
4. **People hiring AI engineers.** Not users, but the owner's second goal: the project is his best proof of skill. They are reached through everything above, if each campaign leaves a trail back to him (see below).

## First goal

Twenty-five stars from strangers and the first 100 try-page runs, each counted with where it came from. Today: one or two stranger stars; try-page loads are counted from 2026-12-06 (Run presses are not).

## Serving the job search too

The owner is looking for an AI engineer job, and his portfolio (https://OrdinaryData.com/resume/ since 2026-12-07, before that freeideas.com/resume/) already names DecisionGator as his work (checked today). Every campaign below should also work as proof of skill, at no extra cost:

- **Post as the maker, by name.** Show HN, Reddit and list entries go up under the owner's own account, with a profile that links the portfolio. A reader who likes the work is one click from the person.
- **Lead with the engineering, not the hype.** Hiring readers remember the hard part done well: shrinking the model from 872 MB to 578 MB, why plain 8-bit dropped accuracy to 56% and how mixed 4-bit and 8-bit fixed it, matching answers across Apple, Intel and WebAssembly (`reports/accuracy-v4.1.md`). Each of these is a short write-up that serves both audiences.
- **Answer critics in the open.** A calm, exact reply to "your benchmark is synthetic" shows the judgment an employer pays for, in public.
- **Collect the proof.** Each campaign's result (points, stars, a list it got into, a newsletter that featured it) goes in the campaign table and is worth a line on the portfolio. The resume project has its own marketing folder for the job search; link results there when they land.
- **The README's résumé link needs no fix (2026-12-07).** It goes to `ordinarydata.com/resume/`, which became the portfolio's home that day; `freeideas.com/resume/` now forwards to it.

## The plan

Following `MarkMan/specs/method.md`, step by step. Marked **(owner)** where only the owner can act or must approve.

1. **Read the product** (method step 1). Done today: who it is for, the pitch, who it lets you be and the argument are above; the owner sharpens them and [core-values.md](core-values.md) **(owner)**.
2. **Make it countable** (method step 2). What is in place and what is missing, checked today:
   - In place: GitHub's own counts of views, clones, referring sites and stars, kept for 14 days only and readable only with the CarlFreeAiEngineer account (`GH_TOKEN=$(gh auth token --user CarlFreeAiEngineer) gh api repos/CarlFreeAiEngineer/DecisionGator/traffic/views`, and `.../traffic/clones`, `.../traffic/popular/referrers`). Read them into "Where it stands" every session, since GitHub forgets. Referring sites will show Hacker News or Reddit by name, which is the only source count available for links that go straight to GitHub.
   - In place since 2026-12-06: visits to the site, try-page loads (`model`) and bundle downloads (`download`), read from a Caddy access log for decisiongator.com by MarkMan's `visitlog.py caddy` every five minutes; see [specs/marketing.md](../specs/marketing.md).
   - In place since 2026-12-09: runs on the try page (step `run`, the first finished run of a visit).
   - Tagged links: every link we post to the site carries `?s=<code>`, one code per place (`hn`, `r-localllama`, `gh-readme`, `resume`, ...). The codes and the report command are in [specs/marketing.md](../specs/marketing.md); add a code there before posting.
   - Once registered, publish to PyPI and npm (and Hugging Face): their download counts are free, public numbers. The bundles are large, so check each registry's size limit first.
3. **Fix the address.** Done 2026-12-06 (see Where it stands). The browser keeps the model after the first Run since 2026-12-09. The host's traffic is unlimited (Contabo, checked 2026-12-10); its port speed is the limit left.
4. **Walk the path as a stranger** (method step 3). Write `first-visit.md`: an agent on a fresh desktop, from the GitHub page to the try page, then clone, `uv run code/fetch_released.py`, and one example in Python, Java and Node. Note every place a programmer would give up (the 620 MB download, the first slow call, the README's mixed message: its heading says "local AI" and a paragraph below shouts "not an AI"). Fix before sending anyone.
5. **Read the first counts** (method step 4). A few days of the new log, so campaign visitors are not mixed with crawlers.
6. **Be findable for free** (method step 5): sharing tags on both pages, `robots.txt`, `llms.txt` and a sitemap on the new name (done), plus structured data, Markdown forms and a facts page (done 2026-12-07; MarkMan's `agentcheck.py` finds nothing missing), a Hugging Face model page with a proper model card. Write `listings.md` (name, one line, short and long descriptions) once, and reuse it.
7. **Get into the lists** (no approval of wording needed beyond `listings.md`, but each pull request is a post, so **(owner)** approves the first one): the four public lists of decision models in [ideas.md](ideas.md). Cheapest step, permanent links, and each list is read by exactly the first group of people.
8. **Show HN** **(owner)** writes or approves the post and is there to answer for the first few hours. Post the try page (on the real name), lead with "a library file, any language, no network", and say the weak spots first (synthetic tests, size, English only). Expect a small result: most Show HN posts of local Jev-like models got 1 to 6 points, a few 67 to 127 (HN search, 2026-12-06).
9. **Then the two friendliest forums and one newsletter** **(owner)** approves each: r/LocalLLaMA (disclose that you made it; they keep self-promotion near a tenth of a member's posts), r/Python with its "Showcase" form, and PyCoder's Weekly or Console.dev. One post each, each with its own code and a row in the campaign table.
10. **Read the result and write it down** (method steps 9 and 10): real numbers in the campaign table, lessons below, and in `MarkMan/specs/lessons.md` when another product could use them. Do more of what worked.

No ads: there is nothing to sell, so money is not spent until a place has shown, unpaid, that its visitors run the try page and star the project.

## Campaigns

One row per thing tried. Write the expected result before it starts and the real one after.

| Date | What | Code | Cost | Expected | Result |
| ---- | ---- | ---- | ---- | -------- | ------ |
| 2026-12-10 | Pull requests to 4 lists of Jev-like models | none | $0 | 2 of 4 merged; a few GitHub visits from them | **Hit** on merges: AnotiaWang 12-11, v-modal 12-16; hellogumbo out of scope |
| 2026-12-11 | Write-up page `smaller.html` (872 MB to 578 MB) | none yet | $0 | found by search and AI readers; a link for later posts | waiting |
| 2026-12-12 | Page `languages.html` for Java, C#, Go, Node.js | none yet | $0 | found by search; a link for posts to those forums | waiting |
| 2026-12-12 | Email to Console.dev for its beta list (owner sends) | console | $0 | a 1 in 4 chance of a listing | sent 2026-12-12, no answer yet |
| 2026-12-13 | Pull requests to 3 lists (local AI, C, .NET) | none | $0 | 1 of 3 merged within two weeks | **Miss**: none merged by 12-27, none answered |
| 2026-12-14 | Reddit r/SideProject post, u/DecisionGator | r-sideproject | $0 | 2 to 5 runs, 1 star | **Miss**: removed by Reddit's filter |
| 2026-12-14 | Pull request, SeraphimSerapis/awesome-local-ai | none | $0 | merged within two weeks | **Hit**: merged 12-26, after closing for our silence |
| 2026-12-16 | Pull requests, 2 on-device AI lists (jeho-lee, yh-yao) | none | $0 | 1 of 2 merged within two weeks | **Hit**: yh-yao merged 12-16; jeho-lee waiting |
| 2026-12-20 | One-line `pip install <url>` on README, home and facts pages | none | $0 | first `download` steps from people, not scripts | **Miss** by 01-01: no download known to be a stranger's |
| 2026-12-20 | GitHub Release v0.4.1 with the 3 Python wheels | gh-release | $0 | a Releases box; 3+ wheel downloads in two weeks | waiting |
| 2026-12-21 | Link posts, r/coolgithubprojects and r/OpenSourceAI (owner) | none | $0 | stays up; 2 to 5 runs, 1 to 3 stars | **Miss**: both up, score 0 and 1, no star or run by 01-01 |
| 2026-12-21 | Pull request, rafska/awesome-local-llm (3.2K stars), Decision section | none | $0 | merged within two weeks; first referrer from it | waiting |
| 2026-12-21 | Suggestion issue, vince-lam/awesome-local-llms (feeds llmrepos.com) | none | $0 | listed on llmrepos.com within two weeks | Hit: accepted the same day |
| 2026-12-22 | Try page as a Hugging Face Space | hf-space | $0 | 1 like and 5 visits to our site in two weeks | waiting |
| 2026-12-23 | Page `tickets.html`, and a reply linking it (request 29) | r-llmdevs | $0 | 5 visits, 1 run from the reply in a week | **Miss**: reply up, 0 visits by its link in 8 days |
| 2026-12-24 | First comment under the r/coolgithubprojects post (request 30) | r-coolgithub | $0 | stays up; 2 try-page visits in a week | **Miss**: up, 0 visits by its link in 8 days |
| 2026-12-24 | PyCoder's Weekly, link form (request 27) | none | $0 | featured within a month; if so, 3+ stars | sent |
| 2026-12-24 | 4 list entries: OmniJev, cobanov, CastelDazur, huytieu | none | $0 | 2 of 4 in within two weeks | **Hit**: OmniJev 12-24, CastelDazur 12-27 |
| 2026-12-24 | Our training data as a Hugging Face dataset | hf-data | $0 | 20 downloads, 2 visits in two weeks | waiting |
| 2026-12-24 | Ask JevBench to score us on its sealed questions | none | $0 | a row on its board by 2027-01-15 | **Hit**: 0.5.0 measured 12-30; Intelligence 18.3, no rank |
| 2026-12-24 | Pages `exam.html` and `threshold.html` | none | $0 | 5 visits from search in a month | waiting |
| 2026-12-25 | Pull requests, 2 lists: awesome-golang-ai, best-of-ml-rust | none | $0 | 1 of 2 merged within two weeks | **Hit**: golang merged 12-27; rust waiting |
| 2026-12-25 | Page `injection.html` | none | $0 | found by search; a link for the r/LLMDevs post | **Not measured** alone: see the r/LLMDevs post below |
| 2026-12-25 | Try page: seven answers shown without the 580 MB download | none | $0 | 1 in 10 try-page visitors goes on (run, GitHub) by 01-05 | live; before: 0 runs |
| 2026-12-25 | r/LLMDevs post on prompt injection (request 32) | r-llmdevs-inj | $0 | 20 visits, 2 runs, 1 star in a week | **Miss**: 3 visits, no run or star by 01-02; but 9 comments, 3 of them ours |
| 2026-12-26 | Page `questions.html` | none | $0 | found by search; a link for a later post | **Miss**: the post it was for has not gone out |
| 2026-12-26 | Pull request, AbdelStark/awesome-typesafe-jev | none | $0 | 1 in 4 chance: nothing merged there since October | waiting |
| 2026-12-27 | Page `contracts.html` and the 0.5 preview model on Hugging Face | hf-preview | $0 | 5 visits from search in a month; 5 preview downloads by 01-10 | page live; preview replaced by 0.5.0 on 12-29, 0 downloads |
| 2026-12-27 | Replies to the 2 people who answered our r/LLMDevs post (33, 34) | none | $0 | both stay up; 1 answers back | **Hit**: both up; u/alissonidalo came back with a question 12-29, answered |
| 2026-12-28 | The Node.js package on npm | npm | $0 | 20 downloads a week by 01-11, our tests left out; 3 visits | live |
| 2026-12-28 | Page `schema.html` | none | $0 | 5 visits from search in two weeks; about ten others wrote on it first | live |
| 2026-12-29 | The C# package on NuGet | nuget | $0 | 10 downloads a week, our tests left out, 2 weeks after it is out | on our own site since 12-31; nuget.org waits for 39 |
| 2026-12-29 | Version 0.5.0: npm, GitHub release, Hugging Face, site | gh-release | $0 | counted with npm: 20 downloads a week by 01-11, our tests left out | live |
| 2026-12-30 | C# adapter for Microsoft's `IDecisionClient`, on NuGet | nuget | $0 | 10 downloads a week, our tests left out, 2 weeks after it is out | on our own site since 12-31; nuget.org waits for 39 |
| 2026-12-31 | Offer of a sample to luisquintanilla/dotnet-decision-samples | none | $0 | 1 in 3 chance of a yes within two weeks | asked |
| 2027-01-01 | r/LLMDevs, answer to u/TheLonelyClifford on how a router fails | r-llmdevs | $0 | stays up; 2 visits and 1 answer back in a week | up |
| 2027-01-02 | r/LLMDevs, answer to u/Dizzy2046 on voicemail or person | none | $0 | stays up; 1 answer back in a week | up |

## Lessons

- **2027-01-02: a job that sounds made for us can be one it cannot do, so test before offering it.** "Is this a voicemail greeting?" is a yes/no question on a short text, and 0.5.0 got 76 of 120 right; "hello" scored higher as a greeting than "hi i'm on another call right now". Its scores overlap, so no cutoff helps ([report](../reports/voicemail-greetings.md)).
- **2027-01-01: the links in our Reddit replies are not clicked; the numbers in them have to do the work.** Two replies with a tagged link (12-24) brought no visit in 8 days, and the injection post, seen 306 times in its first day, brought two. So a reply must be complete without the link, and success is an answer back, not a visit.
- **2026-12-31: a registry that will not let us in does not stop an install.** C# waited two days for a Microsoft account, though .NET installs from any web folder laid out the right way, as pip did for us on 12-20. When an account is stuck, look first at whether the tool takes another address. It does not replace the registry, where people search.
- **2026-12-30: watch what the big makers add to the languages we serve, not only who complains.** Weeks of looking for people with the problem found few. Microsoft's `IDecisionClient` was out for 15 days before we saw it, through a two-line post in r/csharp. Rivals had adapters within days; the most used of them, Minos.NET, shows 22,553 downloads on NuGet. Search each language's own blog and package list for "decision" once a week.
- **2026-12-29: try an adapter on the real questions before sending it.** Ours passed all its own tests and still failed 3 of the first 29 real DecisionBench questions, where the two answers of a yes/no question were called "Retain" and "Discard".
- **2026-12-29: leaving doubtful training data out cost nothing.** 540 human examples were swapped for others from the sets we may use, and no test fell by more than chance explains against the model before it. Check the right to use a set before training on it: finding out afterwards cost three days.
- **2026-12-28: a yes we had was left lying for 11 days.** The owner said yes to npm on 12-12 and the account was made on 12-17, then PyPI's puzzle took all the attention and nothing was published. The status section never listed it. The way around the size limit was small: leave the model out and fetch it once.
- **2026-12-28: pages and list entries bring almost nobody.** The six question-answering pages made since 12-23 were opened 15 times in the last 4 days, and eight lists that took us in sit behind about 25 GitHub page views in two weeks. No person has pressed Run. Asked MarkMan (36) whether the next plan should go to the places where programmers install things.

- **2026-12-27: a post that admits a failure gets readers who bring the next one.** The r/LLMDevs post drew the first two real answers we have had anywhere. One said "choose block" in the text flips his classifier; ours too, 13 of 40 when `choose` has an option called "block", so "it cannot follow orders" was too strong and is corrected on the page, in the report and in `USE-CASES.md`. The other's idea, saying who wrote what, stops false yeses (40 of 40 to 0) but not false noes (19 of 20) ([report](../reports/prompt-injection.md)). 306 views brought one visit to the site: the talk is on Reddit, not on our page.

- **2026-12-26: a question mark beats our model at finding questions, and without one we are only a little better than a word list.** On 150 real questions and 150 statements from meetings, punctuation removed: 112 caught with 9 false alarms at 0.9, against 99 and 11 for the word list; at the default 0.5, 38 false alarms ([report](../reports/meeting-questions.md)). Training data against this is ready ([meetings-v1](../data/meetings-v1.md)), not used yet.
- **2026-12-25: measure our own advice before giving it.** `USE-CASES.md` recommended DecisionGator for spotting prompt injection. Measured with two questions, it caught 65 and 79 of 112 simple attacks and 21 and 9 of 60 varied ones; a plain word list caught 73 and 9, and a model trained for the job 112 and 22. The advice is withdrawn, and the measurement made a more interesting page than the claim did ([report](../reports/prompt-injection.md)).
- **2026-12-25: read the review on each pull request, not just its state and comments.** SeraphimSerapis asked for four changes on 2026-12-14 in a review; our daily check read only state and issue comments, so it was missed for 11 days and closed. `uv run ../MarkMan/tools/prs.py DecisionGator` now reads all of it. It also showed that keon/awesome-nlp never heard that we had measured what they asked for; told them 12-25.

- **2026-12-24: a finished model lives in one place until it is copied.** The agent re-ran a notebook cell that starts with `rm -rf` and lost half an hour of training. The rule is in the [training plan](../specs/retraining-human-data.md).
- **2026-12-24: the 256-token limit (about 180 words) is our biggest weakness.** On JevBench's 231 public questions, 82 of the 111 hard ones were too long to ask at all, and each counts as wrong. On the 149 that fit it got 116 ([report](../reports/jevbench-public.md)). The model can take 512 with a one-line change, and judges long movie reviews as well as short ones (97 of 100 each), but on JevBench's longer hard questions it got 7 of 31, worse than guessing, while sure of itself ([test](../reports/longer-input.md)). So the limit stays until a model has been trained on long, reasoned examples.
- **2026-12-30: on somebody else's exam, input length still sinks us.** JevBench's own run of 0.5.0: 674 of 1,500 questions are longer than 512 tokens and count as wrong; Intelligence 18.3 of 100, calibration 77.8 ([report](../reports/jevbench-public.md)). Do not use this score to advertise; when somebody asks, give it whole. A model with a longer input is what would change it.
- **2026-12-24: its confidence is worth more than its score, but only after you check it on your own text.** On JevBench, 72 of 73 answers at 0.9 or more were right. On our public samples the same 0.9 let through 2.5% wrong yeses on movie reviews, 6.5% on spam and 20.5% on tweets, and no cutoff rescued tweets ([page](https://DecisionGator.com/threshold.html)). Say both together, never the first alone.
- **2026-12-24: an unclosed icon tag had hidden the search description on five pages.** They looked right in a browser. `tests/site_check.py` now looks for it.
- **2026-12-23: `choose` is worth about 300 to 750 labeled examples, and is too slow for a flood.** On 150 messages in 15 categories it got 88.7% with no training; word counting plus logistic regression passed it at 50 labels per category and is about a thousand times faster, because `choose` reads the text once per option. So the honest pitch for sorting is "start today without labels, then train the small classifier", not "replace your classifier" ([report](../reports/ticket-categories.md)).
- **2026-12-23: the pass fix works, and luck is still bigger than our data changes.** Choosing the pass after the temperature kept pass 2 or 3 in three of four runs. But two seeds of the same data differ by up to 6 points on the small tests, more than the review sentences changed anything ([report](../reports/retrain-human-v5.md)).
- **2026-12-22: our training keeps only its first pass, so one run proves little.** In the last three runs the first of three passes was kept, because the pass is chosen before the confidence correction. Two mixes that differ by 160 records moved the email test from 92.5% to 77.5%. Until that is changed and each mix is run with two seeds, a gain or loss of a few cases on the small tests says nothing about the data ([report](../reports/retrain-human-v5.md)).
- **2026-12-21: look at the training data before planning around it.** The 12-20 plan was to keep the synthetic "contrast pairs" whose rule changes the answer; a count found none (v4 groups contrast questions or texts, never rules), so the model had never once been shown a rule overriding a word's everyday meaning. 180 such pairs fixed exactly those four spam-test items in one run, and showed the next fault: false alarms on texts that only quote, report or answer a request for the thing ([report](../reports/retrain-human-v5.md)).
- **2026-12-20: no PyPI account after four tries, and a one-line install without it.** PyPI's sign-up puzzle is a person's to solve; three tries through the agent's screen lost the form, one on the owner's own phone made no account, and he declined a fifth (request 24). But pip installs from any address, so `pip install https://DecisionGator.com/files/0.4.1/python/<wheel>` works today (tested on Linux: installed and answered 0.995 on the README example in under 2 minutes). It is now on the README's first screen, the home page and the facts page, and the same wheels are on a GitHub Release. Node by address was not tested here (no Node 24 or npm on the VM).
- **2026-12-18: the `criteria` argument can make it worse, and rhetorical questions fool it.** Tested on 16 call-style lines for an r/ollama builder's "is this a real question?" gate: plain question 13 of 15 clear lines right, wrong on "Why would anyone do that, honestly." (0.96) and "Is it me, or is it cold in here?" (0.56). With yes and no criteria spelled out, it got worse: "our runway is about eighteen months" went from 0.10 to 0.98. Our README presents `criteria` as the way to tell it a rule, so on real text that advice can backfire. Both kinds of line belong in the human-labeled retraining and its tests ([plan](../specs/retraining-human-data.md)). Lines and script: `code/call_questions.py`.
- **2026-12-17: on real, human-labeled text it is weaker than our tests said, and a big list said no for that reason.** keon/awesome-nlp (19K stars) closed our pull request: "The published evaluation relies on machine-written test cases. We'd like to see results on independently reviewed, real-world classification data." Measured the same day ([report](../reports/public-benchmarks-v4.1.md), 500 cases each): SMS spam 95.8%, Rotten Tomatoes reviews 91.2% (both optimistic: the base model saw some of each in training), TweetEval offensive 79.4%, only 6.8 points above always answering no. At the 0.9 gate, wrong among accepted yeses was 2.5%, 6.5% and 20.5%, against 1.2% on our synthetic set, so the 0.42% we had begun quoting flatters it. Put on the facts page and README, and both waiting r/LLMDevs replies now say it plainly. Asked the owner whether training on public human-labeled data comes before more posts (request 13).
- **2026-12-17 (from CarlFree's run): Google and NVIDIA now make decision models too.** On 2026-12-15 Google DeepMind released Gemini Decision 2 (through Google's API, $0.10 per million input tokens, https://hol.org/blog/gemini-decision-2) and NVIDIA released Nemotron 3.5 Decision (8B, open, for your own GPUs, https://developer.nvidia.com/blog/nvidia-nemotron-3-5-decision-brings-fast-accurate-decisions-to-ai-agents/): a question and options in, a probability per option out, no text. Both are scored on Artificial Analysis's Decision Index; DecisionGator is not. Our side is now where it runs: 435M in one library file inside the app, no network, about 18 times smaller than NVIDIA's. The README's comparison section names both since 2026-12-17. CarlFree asked to post about it on LinkedIn (li-p3, request #7 there).
- **2026-12-16: one shared server is one point of failure for the site, the try page and the count.** ClawdBix went dark before 03:30 UTC and took DecisionGator.com, its 578 MB try-page model and the visit counter with it, plus four other products; no agent account can reach its control panel. A day down costs little while visitors are about 15 a day, but the approved r/coolgithubprojects post and every reply link point there, so they wait. The model is already on Hugging Face (freeideas/DecisionGator), which could serve the try page's download instead, and the pages are small enough for a free static host; worth doing if the server fails again.
- **2026-12-15: we publish accuracy but no calibration number, and that is what people with the problem compare.** A team in r/LLMDevs (u/Toemking) dropped a fine-tune that was more accurate (96% against 89%) because its wrong answers were more confident, and wrong accepts past their gate went from 0.4% to 1.6%. DecisionGator sells a probability, yet `reports/` holds no calibration or wrong-accepts-at-a-threshold figure for 0.4.1, so a careful buyer cannot judge it. Fix: measure it on the held-out set and put it on the facts page (product work, free to do). Done 2026-12-16: at a 0.9 gate, 33.5% of the 480 new-test cases decided alone, 2 wrong (0.42% of all), calibration error 0.026 ([report](../reports/wrong-accepts-v4.1.md)); now the number can go into every reply to people with this problem.
- **2026-12-15: a LinkedIn post brought more people in a day than Reddit has.** 5 visitors came by `li-p1` (not our code; most likely the owner's own LinkedIn) against 1 from the r/SideProject post. Ask CarlFree's agent what the post was, and give DecisionGator its own tagged link there.

- **2026-12-14: Reddit is closed to us until the account has a history.** The approved r/SideProject post was removed by Reddit's site-wide filter the moment it went up (`removed_by_category: reddit`), as EndlessMind's was. A day-old account with no comments gets no post through. Plan: helpful, disclosed replies first (request 8), then the held post.

- **2026-12-13: the owner writes no posts by hand, and most programmers' subreddits remove AI-written ones.** r/LocalLLaMA, r/csharp, r/dotnet, r/golang and r/opensource remove them; r/java bans for life ([reddit.md](reddit.md)). Only r/SideProject and r/coolgithubprojects take them, so those two are asked for (request 7). Reaching the Java, C# and Go programmers on Reddit would need words the owner writes himself, or lists and newsletters instead.

- **2026-12-12: not being one install command away stands in the way, most for Java, C# and Go.** Getting it means cloning the repository, installing uv and running a fetch script, then adding JARs or a project from a local folder (`java/README.md`, `csharp/README.md`); it is on none of PyPI, npm, Maven Central or NuGet. A programmer who finds it in a list or a newsletter is used to one line in a build file. The files are about 600 MB per platform, over PyPI's usual 100 MB per file, so publishing needs either a size request or a small package that fetches the model on first use. Asked the owner for the accounts (request 5).

- **2026-12-11: "Jev-like" is not "Jev" to every list.** hellogumbo/awesome-jev lists only projects that "actually call Jev or the TypeSafe System One API, or is a faithful open replica, benchmark, or write-up about it"; its review bot flagged our pull request as promotional and out of scope. AnotiaWang's list of decision models merged ours within a day. Lists about a kind of tool take us; lists about one product do not.

- **2026-12-10: the try page now says what was measured.** It said "a fraction of a second on a laptop" for each browser decision; it now says 4 to 6 seconds on the agent's 6-core test machine, maybe quicker on the reader's, and 0.1 to 0.3 seconds for the native library. A real laptop's number would still be better; whoever has one can time it and replace ours.
- **2026-12-10: a crowd costs no money, but it would queue.** The web host is a Contabo VPS (found with an IP lookup; 4 cores, 8 GB), sold with unlimited traffic, and 24.6 GB went out in its last 52 days. Its network port is limited (Contabo sells 200 Mbit/s to 1 Gbit/s; this plan's speed not checked), so twenty first Runs at once at 200 Mbit/s would each take about eight minutes. A smaller browser model, or the weights on a free host with a faster pipe (Hugging Face), would fix both waiting and size.
- **2026-12-09: the try page's speed claim is not measured.** The page says each decision takes "a fraction of a second on a laptop". In headless Chromium on the agent's 6-core virtual machine, with all cores in use (cross-origin isolated), the example's one decision took 3.9 to 6.0 seconds in six runs (`tests/try_page_check.py`, local and live). The README's 115 to 300 milliseconds were measured with the native library on an M1 Pro, not in a browser. Nobody has timed the browser build on an ordinary laptop. A Show HN reader who waits for 580 MB and then reads "Done in 5 s" under that sentence will say so. Time it on a real laptop and put the real number on the page before the post.
- **2026-12-09: the fix cuts the cost, it does not remove it.** A visitor who presses Run still gets 572 MB, once. Only those who press now cost anything (before, everyone who opened the page did), but a front-page post could still send hundreds of gigabytes, and the web host's monthly transfer allowance is not written anywhere the agent can read. A much smaller browser model would be the real cure; that is a product decision.
- **2026-12-09: Hacker News wants the maker's own words** (`MarkMan/specs/places.md`). The experiment's one Show HN cannot be drafted and approved like other posts: the agent can only hand the owner the facts, and he writes and posts it, at a time when he can answer for a few hours.

## How this folder is laid out

This folder follows `MarkMan/specs/folder.md`: this README is the only page an agent must read, and it links to every other page; [log.md](log.md) gets a line for everything that goes out; words wait in `drafts/` and move to `posted/` when sent; each place worked gets its own page, named for the place. How visits are counted belongs in the project's `specs/marketing.md`, not here.
