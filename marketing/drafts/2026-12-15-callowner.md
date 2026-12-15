# Calling the owner when a step needs him live (request 10)

Your answer to request 9: "We need to figure out a better way to do this. Maybe ringing my phone or my MacBook Pro talking to me."

Built 2026-12-15: `MarkMan/tools/callowner.py`. An agent runs `callowner.py send "DecisionGator needs you for 5 minutes: ..."`; your MacBook Pro plays a sound and says it aloud, and your iPhone gets an urgent notification. It works only between 11:00 and 22:00 Irish time. It is free (ntfy.sh, no account); the private topic name is in ~/creds at `config/ntfy/owner-topic`. Tested end to end from the VM today.

To switch it on (once, about 2 minutes):

1. On your Mac, have any agent (or a terminal) pull MarkMan and run: `uv run ~/prjx/MarkMan/tools/callowner.py install` (it starts at every login; the Mac says "Call owner is on").
2. On your iPhone, install the free "ntfy" app, tap +, and subscribe to the topic that `uv run ~/prjx/MarkMan/tools/callowner.py topic` prints (server ntfy.sh).

Then for PyPI and npm: in the afternoon run I fill in both sign-up forms on DecisionGator's desktop and call you; you connect over VNC and solve the two puzzles (about 5 minutes).
