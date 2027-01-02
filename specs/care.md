# Looking after DecisionGator

What a care run does here ([FrontDesk's care.md](../../FrontDesk/specs/care.md) is the order; this page is what is particular to this product). Written 2026-12-19.

## Chores

None but the reports and errors below. Once a week, Monday. (News and visit counting run by themselves from contabix's crontab; the daily run looks after marketing.)

## Reports and messages

DecisionGator.com is static files with no form and no database, so nothing reaches MailChek's site inbox. People write in two places:

- GitHub issues and pull requests: `gh issue list --state open` and `gh pr list --state open` in this repo. Mark an issue done with `gh issue close <n> --comment "<what you did>"`; a comment is public, so write it as for a stranger and keep private details out. A pull request from a stranger is a question for the owner unless it is a plain typo fix.
- Email to Carl@DecisionGator.com, the address on every page: MailChek sorts that mail, not this run.

## Errors

The site has no service of its own; its errors are Caddy's. On contabix (`ssh ace@ordinarydata.com`) the access log is `/var/log/caddy/decisiongator.log` (JSON lines; a new file starts at 00:00 UTC and one older file, `decisiongator-<date>-time.log`, is kept, so together they reach back one to two days). List what failed, leaving out the usual probes:

`ssh ace@ordinarydata.com 'sudo cat /var/log/caddy/decisiongator.log | jq -r "select(.status>=400) | \"\(.status) \(.request.uri)\"" | grep -viE "wp-|xmlrpc|\.php|\.env|\.git|actuator|config|admin" | sort | uniq -c | sort -rn'`

Most 404s are scanners. A scanner sends `Accept: */*` with no `Sec-Fetch-*` headers and also follows names it finds inside the JavaScript (for example `files/0.4.1/web/ort.wasm.bundle.min.mjs`, which the browser never asks for); a 404 like that is not a fault. A real browser sends `Sec-Fetch-Dest`. `/favicon.ico` 404s are harmless: every page names its own icon.

The news job: `ssh ace@ordinarydata.com 'sudo journalctl -t decisiongator-news --since "8 days ago" --no-pager | grep -iE "error|traceback|fail" | tail'`. Where the site lives and how it is deployed: [web-host.md](web-host.md).

## Wishes

## Done
- 2027-01-02: confirmed the log fix of 2026-12-26: only two log files remain, both from the last two days, as the privacy page promises. No open issues or pull requests; the 404s were scanners and a research crawler guessing page names; every page in the live sitemap opens; news job healthy. Nothing to fix.
- 2026-12-26: the privacy page says the server log is deleted within two days, but it reached back to 2026-12-17: Caddy drops old lines only when a new file starts, and this one only did so at 10 MiB. Added `roll_at 00:00` to its log block.. No open issues or pull requests; the 404s were scanners and MarkMan's own checker; news job healthy.
- 2026-12-19: no care page yet; wrote this one. No open issues or pull requests. Site errors since 2026-12-17 were all scanners; news job healthy. Nothing to fix.
