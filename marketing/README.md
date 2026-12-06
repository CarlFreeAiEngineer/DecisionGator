# marketing/: the plan, what has been tried, and what it taught

How to market a product is in `MarkMan/specs/method.md`; the rules every campaign follows (measure first, honest and in the open, few real accounts, spend small) are in `MarkMan/README.md`. Lessons about DecisionGator itself stay on this page; lessons that would help any product go to `MarkMan/specs/lessons.md`.

**Nothing is sent or posted without the owner's approval.** Agents draft; the owner approves; then the words move from `drafts/` to `posted/` and get a line in [log.md](log.md) the same day.

## Pages here

| Page                             | What it holds                                          |
| -------------------------------- | ------------------------------------------------------ |
| [core-values.md](core-values.md) | What DecisionGator believes (draft for the owner)      |
| [log.md](log.md)                 | Every post made and message sent, newest first         |
| [ideas.md](ideas.md)             | Places found by research, not yet tried                |

## Where it stands (2026-12-06)

Every line below was checked today, and says how.

- **The product works and is free.** Version 0.4.1 is the latest release: Python, Java, JavaScript, C#, C, Rust and Go on Apple silicon Macs, Windows x64 and Linux x64, plus a browser build (the project's `README.md`). License Apache-2.0 (`LICENSE`). 435 of 480 held-out yes/no test cases right (90.6%), on synthetic, machine-written tests; no human-reviewed benchmark yet (`reports/accuracy-v4.1.md`). A candidate 0.4.2 that routes short option labels better is trained but not released (`reports/v4.2/README.md`).
- **GitHub, last 14 days** (read with `gh api .../traffic/...` using the CarlFreeAiEngineer account; the default `freeideas` account gets "Must have push access"): **0 page views**, 90 clones by 78 cloners, no referring sites. Clones with no views means the clones are machines (the owner's own fetches, build checks, mirrors and crawlers), not people reading the page. In plain terms: nobody is visiting.
- **Stars: 4**, forks 0. One star is the owner's own `freeideas` account; two came on 2026-10-05 from accounts whose names end in "upland" (perhaps people the owner knows); one from a stranger on 2026-09-28. So, at most one or two stars from strangers in ten weeks.
- **Downloads and try-page runs: not counted at all.** The bundles and the try page are served by Caddy on the owner's server, and the Caddy site block for them has no `log` line; `/var/log/caddy` is empty (read over SSH today). There are no GitHub Releases, so GitHub counts no downloads either.
- **Not in any package registry.** The names `decisiongator` are free on PyPI and npm (both answer 404), and nothing is on Hugging Face under the name. The README says registry publication "comes later".
- **Never posted anywhere.** Hacker News search (hn.algolia.com) finds nothing under the name. The project is in none of the four public lists of Jev-like decision models checked today, though rivals are (see [ideas.md](ideas.md)).
- **The address problem.** DecisionGator.com does not resolve, and `whois` says the name is not registered: anyone can buy it, including someone else. The try page, the downloads and the GitHub "homepage" link all sit on `62-84-178-253.sslip.io`, a free service that turns a server's number into a name. What that means for marketing:
  - It looks like a throwaway or a trap. A programmer deciding in two seconds whether to click a link on Hacker News or Reddit sees a number where a name should be. Some company networks and link filters treat such addresses as suspect (believed, not tested).
  - Every link posted is tied to one server's number. If the server moves, every link ever posted breaks, and the name earns nothing over time: no one remembers it, and search engines credit the number, not the product.
  - The host is shared with other apps, so the product cannot have its own `robots.txt`, `llms.txt` or sitemap at the root (the root `robots.txt` answers 404 today), and the DecisionGator pages were once taken off by mistake (2026-10-10 to 2026-10-20, from a comment in the server's Caddyfile).
  - For the job search it is worse: a recruiter's first look at the owner's best work is a raw server address.
  - The fix is cheap and only the owner can do it: register DecisionGator.com (a .com costs roughly $10 to $15 a year, believed), point it at the same server, and have the old sslip.io address forward to it. Do this before any post goes out, so every link we ever post carries the real name.
- **A cost risk on the try page.** It loads the 572 MB browser bundle on every visit (the server sends `Cache-Control: no-store`, checked today with `curl -I`; the `released/web` folder is 572 MB). A Show HN post that brings 1,000 visitors would send about half a terabyte. Check the server's monthly transfer allowance before any campaign points at the try page, and consider letting browsers keep the weights.
- **Sharing tags missing.** The site's pages have a title and a description but no sharing tags (`og:` or `twitter:`), so a link pasted into Slack, LinkedIn or X shows no picture and no summary (checked with `curl`).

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

Twenty-five stars from strangers and the first 100 try-page runs, each counted with where it came from. Today: one or two stranger stars, and runs are not counted.

## Serving the job search too

The owner is looking for an AI engineer job, and his portfolio (https://freeideas.com/resume/) already names DecisionGator as his work (checked today). Every campaign below should also work as proof of skill, at no extra cost:

- **Post as the maker, by name.** Show HN, Reddit and list entries go up under the owner's own account, with a profile that links the portfolio. A reader who likes the work is one click from the person.
- **Lead with the engineering, not the hype.** Hiring readers remember the hard part done well: shrinking the model from 872 MB to 578 MB, why plain 8-bit dropped accuracy to 56% and how mixed 4-bit and 8-bit fixed it, matching answers across Apple, Intel and WebAssembly (`reports/accuracy-v4.1.md`). Each of these is a short write-up that serves both audiences.
- **Answer critics in the open.** A calm, exact reply to "your benchmark is synthetic" shows the judgment an employer pays for, in public.
- **Collect the proof.** Each campaign's result (points, stars, a list it got into, a newsletter that featured it) goes in the campaign table and is worth a line on the portfolio. The resume project has its own marketing folder for the job search; link results there when they land.
- **Fix the README's résumé link.** The project README's "résumé and other work" link goes to `ordinarydata.com/resume/`, which forwards to `freeideas.com/resume/` (checked today). Pointing it straight at the portfolio is a small change for the project's maintainers, not this folder.

## The plan

Following `MarkMan/specs/method.md`, step by step. Marked **(owner)** where only the owner can act or must approve.

1. **Read the product** (method step 1). Done today: who it is for, the pitch, who it lets you be and the argument are above; the owner sharpens them and [core-values.md](core-values.md) **(owner)**.
2. **Make it countable** (method step 2). What is in place and what is missing, checked today:
   - In place: GitHub's own counts of views, clones, referring sites and stars, kept for 14 days only and readable only with the CarlFreeAiEngineer account (`GH_TOKEN=$(gh auth token --user CarlFreeAiEngineer) gh api repos/CarlFreeAiEngineer/DecisionGator/traffic/views`, and `.../traffic/clones`, `.../traffic/popular/referrers`). Read them into "Where it stands" every session, since GitHub forgets. Referring sites will show Hacker News or Reddit by name, which is the only source count available for links that go straight to GitHub.
   - Missing: any count of visits to the site, try-page runs and bundle downloads. No visit log of any kind exists for DecisionGator: the project has no visitlog and no `specs/marketing.md`, and Caddy writes no access log for it. `MarkMan/tools/visitlog.py` counts only inside a program that serves pages, and this site is static files, the same gap EndlessMind has. The fix that serves both: give `visitlog.py` a way to read a Caddy access log (a change in MarkMan), then add a `log` line to the DecisionGator block in the Caddyfile. Count three steps: page visit, try-page Run pressed (the page would need to call a tiny counting address, a change to `website/try.html`), and bundle downloaded (a request for a file under `files/`). The owner approves the server change **(owner)**.
   - Then tagged links: every link we post to the site carries `?s=<code>`, one code per place (`hn`, `r-localllama`, `r-python`, `aw-decision-models`, ...). The codes and the report command go in the project's `specs/marketing.md`, written when counting is fitted.
   - Once registered, publish to PyPI and npm (and Hugging Face): their download counts are free, public numbers. The bundles are large, so check each registry's size limit first.
3. **Fix the address** **(owner)**: register DecisionGator.com before anyone else does, point it at the server, forward the sslip.io address to it, and change the README and GitHub homepage links. Check the server's transfer allowance against the try page's 572 MB per visit.
4. **Walk the path as a stranger** (method step 3). Write `first-visit.md`: an agent on a fresh desktop, from the GitHub page to the try page, then clone, `uv run code/fetch_released.py`, and one example in Python, Java and Node. Note every place a programmer would give up (the 620 MB download, the first slow call, the README's mixed message: its heading says "local AI" and a paragraph below shouts "not an AI"). Fix before sending anyone.
5. **Read the first counts** (method step 4). A few days of the new log, so campaign visitors are not mixed with crawlers.
6. **Be findable for free** (method step 5): sharing tags on both pages, `robots.txt`, `llms.txt` and a sitemap on the new name, a Hugging Face model page with a proper model card. Write `listings.md` (name, one line, short and long descriptions) once, and reuse it.
7. **Get into the lists** (no approval of wording needed beyond `listings.md`, but each pull request is a post, so **(owner)** approves the first one): the four public lists of decision models in [ideas.md](ideas.md). Cheapest step, permanent links, and each list is read by exactly the first group of people.
8. **Show HN** **(owner)** writes or approves the post and is there to answer for the first few hours. Post the try page (on the real name), lead with "a library file, any language, no network", and say the weak spots first (synthetic tests, size, English only). Expect a small result: most Show HN posts of local Jev-like models got 1 to 6 points, a few 67 to 127 (HN search, 2026-12-06).
9. **Then the two friendliest forums and one newsletter** **(owner)** approves each: r/LocalLLaMA (disclose that you made it; they keep self-promotion near a tenth of a member's posts), r/Python with its "Showcase" form, and PyCoder's Weekly or Console.dev. One post each, each with its own code and a row in the campaign table.
10. **Read the result and write it down** (method steps 9 and 10): real numbers in the campaign table, lessons below, and in `MarkMan/specs/lessons.md` when another product could use them. Do more of what worked.

No ads: there is nothing to sell, so money is not spent until a place has shown, unpaid, that its visitors run the try page and star the project.

## Campaigns

One row per thing tried. Write the expected result before it starts and the real one after.

| Date | What | Code | Cost | Expected | Result |
| ---- | ---- | ---- | ---- | -------- | ------ |

## Lessons

None yet.

## How this folder is laid out

This folder follows `MarkMan/specs/folder.md`: this README is the only page an agent must read, and it links to every other page; [log.md](log.md) gets a line for everything that goes out; words wait in `drafts/` and move to `posted/` when sent; each place worked gets its own page, named for the place. How visits are counted belongs in the project's `specs/marketing.md`, not here.
