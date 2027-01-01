# Counting visits to DecisionGator.com

How visits to https://DecisionGator.com/, try-page loads and bundle downloads are counted, and how to read the numbers. The plan and campaigns are in [../marketing/README.md](../marketing/README.md). The tool and its rules are MarkMan's: `MarkMan/tools/visitlog.py` and `MarkMan/specs/measurement.md` (section "A static site").

## How it works

The site is plain files served by Caddy on the web host ([web-host.md](web-host.md)). Counting stopped on 2026-12-16 when ClawdBix, the old host, was lost with its database and log (no counts before 2026-12-17 survive); it was set up again on contabix on 2026-12-17, as below. Since 2026-12-06 Caddy writes an access log for decisiongator.com only, and every five minutes a copy of MarkMan's `visitlog.py` reads its new lines into a small database. No cookies and no script on the page. Since 2026-12-14 (version 9) the database keeps each visitor's IP address and its rough place (DB-IP files in `~/DecisionGatorCount`, refreshed monthly by cron) for 12 months, then blanks the IP; the privacy page, https://DecisionGator.com/privacy.html, says so. The log itself also holds IP addresses, so it stays at most 10 MiB plus one older file and nothing in it is kept past 48 hours.

Nothing changes in DNS: the name already points at this server.

## Steps

| Step       | What it means                          | What is counted                                         |
| ---------- | -------------------------------------- | ------------------------------------------------------- |
| page views | someone opened a page                  | GET answered 200 with an HTML page, any path            |
| try        | someone opened the try page            | the page view of `/try.html` (in the report's pages)    |
| `model`    | a first Run began the download         | `/files/<version>/web/weights-1.bin` fetched (200, 206) |
| `run`      | someone ran the example on the try page | `/ran.txt` fetched (200)                               |
| `download` | someone downloaded a native bundle     | see the list below                                      |

Since 2026-12-09 the try page downloads the model only when Run is first pressed, and the browser keeps it afterwards (`website/README.md`). So `model` is a new visitor's first Run starting the download (`weights-1.bin` is the first and largest of the four weights files), and a returning visitor fetches no weights at all. `run` is the count the experiment uses: the page fetches `/ran.txt` after the first run of a visit finishes with an answer. Before 2026-12-09 `model` meant only that the page was opened in a real browser.

`download` is one of the files that make up a real install, as `code/fetch_released.py` downloads them from `/files/<version>/`: `linux-x64/`, `macos-arm64/` or `windows-x64/model.onnx`, `standalone-windows-x64/decisiongator_standalone.dll`, a `python/*.whl`, a `node/*.tgz`, or a `java/decisiongator-java-<version>-<platform>.jar`. Smaller files (READMEs, checksums, headers) are not counted.

Each step counts once per visitor per day. CarlFree's agent installs the wheels for its tests at about 02:20 to 02:40; those are not people. A download by `fetch_released.py` counts (it names itself honestly), but it is credited to `(direct)`, since a program cannot be tied to the browser visit that led to it. Downloads by crawlers, AI readers and programs posing as browsers are kept but left out of the totals (the report prints them on the "left out" line).

The old address (`62-84-178-253.sslip.io/DecisionGator/files/`), still used by older copies of `fetch_released.py`, is not counted.

## Source codes

Every link we post carries `?s=<code>`, one code per place. Add a row before posting.

| Code           | Where the link is                                       |
| -------------- | ------------------------------------------------------- |
| `own`          | the owner's own visits; reports leave that visitor out  |
| `hn`           | Hacker News (Show HN)                                   |
| `r-localllama` | Reddit r/LocalLLaMA                                     |
| `r-sideproject`| Reddit r/SideProject                                    |
| `r-coolgithub` | Reddit r/coolgithubprojects                             |
| `gh-readme`    | the project README on GitHub                            |
| `gh-release` | the release notes on GitHub                             |
| `npm`          | the package page on npm (2026-12-28)                    |
| `nuget`        | the package page on NuGet (since 2026-12-31 from our own site; not on nuget.org yet) |
| `hf`           | the Hugging Face model page (if the owner says yes)     |
| `hf-space`     | the try page on Hugging Face (2026-12-22)               |
| `hf-data`                | the training data on Hugging Face (2026-12-24)          |
| `hf-preview`   | the 0.5 preview's card on Hugging Face (2026-12-27 to 12-29, deleted) |
| `r-voiceagents` | a post in Reddit r/voiceagents on noticing questions (draft of 2026-12-27) |
| `resume`       | the owner's portfolio, https://freeideas.com/resume/    |
| `console`      | the email suggesting it to Console.dev (2026-12-12)     |
| `r-llmdevs`    | replies in Reddit r/LLMDevs (2026-12-14); also on `/tickets.html` (2026-12-23) |
| `r-llmdevs-inj` | a post in Reddit r/LLMDevs on prompt injection (asked for 2026-12-25) |
| `li-p1`        | a LinkedIn post, not ours; first seen 2026-12-15 (5 visitors), likely CarlFree's |

Open any page with `?s=own` once a day when testing. Links that leave out the code are filed under the referring site or `(direct)`.

## Reading the numbers

From another machine:

```
ssh ace@ordinarydata.com '~/.local/bin/uv run --script ~/DecisionGatorCount/visitlog.py report ~/DecisionGatorCount/visits.sqlite3 --days 30'
```

Add `--json` for a program to read.

## Where everything lives (on the web host)

- Caddy rules: `/etc/caddy/Caddyfile`, the `log decisiongator` block beside `log f4` in the catch-all `https://` block, and `decisiongator.com` among the exceptions of `@not_logged`. The log is `/var/log/caddy/decisiongator.log` (owner `caddy`, mode 0640; if `caddy validate` is run as root before the first reload it creates the file as root and the reload fails, so `chown caddy:caddy` it). The file before this change: `/etc/caddy/Caddyfile.before-decisiongator-log-2026-12-17`.
- Places: DB-IP files in `~/DecisionGatorCount`, refreshed by ace's cron on the 3rd of each month at 05:30 (`visitlog.py geo .`).
- Tool and database: `~/DecisionGatorCount/visitlog.py` (an unchanged copy of `MarkMan/tools/visitlog.py`, version 13 since 2027-01-01; to update, copy it again) and `~/DecisionGatorCount/visits.sqlite3`.
- Timer: `/etc/systemd/system/visitlog-decisiongator.timer` runs `visitlog-decisiongator.service` every five minutes as `ace` with group `caddy`, which holds the exact command and step patterns (`model`, `run`, `download`). Its output: `sudo journalctl -u visitlog-decisiongator`.
- When a new version's files get new names (say the weights are no longer `weights-1.bin`), change the patterns in the service and run `sudo systemctl daemon-reload`.
