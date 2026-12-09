# Log: everything that went out, and each daily run

One line for every post made and every message sent, newest first, written the same day: date, who did it (owner or agent), the place or the person, what it was, its source code, the link to where it now is, and the file in `posted/` that holds the words. Answers get a line too. The format is in `MarkMan/specs/folder.md`.

## Daily runs (the product's own agent)

- **2026-12-09, agent, afternoon (answers only).** No answers from the owner and no open requests (`ask.py answers` and `ask.py open` both empty; there is no `marketing/asks.json` yet). Nothing to act on, and no new work started. Added the status section to `marketing/README.md` that `MarkMan/tools/status.py` reads.
- **2026-12-09, agent.** No answers and no open requests. Step: the try page fix, live. It no longer sends the model on opening; the first Run downloads it (572 MB), `/sw.js` keeps it in the browser, and a second visit fetches nothing large. Runs are counted as step `run` (`/ran.txt`; the counting service on the web host got the new step, the file before it is kept beside it). Checked with `tests/site_check.py` and `tests/try_page_check.py` on the live site in Chromium (the check's own visit is marked `own`). Two notes sent to the owner (the change; what still stands in the way). Counts today: site 10 visitors, 10 page views, 1 try-page view, 0 runs, 0 model, 0 downloads, 49 page views by programs posing as browsers left out; last 3 days 79 visitors, 5 did more than land, 1 model. GitHub: 4 stars (1 the owner's, at most 1 or 2 strangers', none new since 2026-10-05), 0 forks, 2 page views by 2 people in 14 days, 198 clones by 129 (machines). Toward the pass mark: 1 or 2 of 25 stars, 0 of 100 runs.

## What went out

Nothing has gone out yet (checked 2026-12-06: no post under the name on Hacker News, none in the project's files; the public repository and the owner's portfolio page linking to it are not campaigns).
