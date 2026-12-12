Drafted: 2026-12-12T06:22Z
Sent: 2026-12-12 11:54 UTC by the owner from Gmail, words unchanged from the draft (checked with maildraft.py; only the line wrapping differs). Link code: console.
To: Console <hello@console.dev>
From: Carl Free <carl@freeideas.com>
Subject: Tool suggestion: DecisionGator, a yes/no text model as a plain library (beta, v0.4.1)

Hi David,

I'm Carl Free, and I make DecisionGator. Your About page says to email suggestions here, so here is one for the beta list (it is pre-1.0, version 0.4.1).

What it is: a library file (.dll / .so / .dylib) with a small model inside. You call is_yes(text, "Is this person asking for an appointment?") and get a boolean and a probability back, or pick one option from a list, from Python, Java, C#, Go, Rust, C, Node.js or the browser. It runs on the local CPU: no network, no account, no API key, no per-call bill.

Try it without installing anything: https://DecisionGator.com/try.html?s=console (runs in your browser; the first Run downloads the model once).
Source and docs (Apache-2.0): https://github.com/CarlFreeAiEngineer/DecisionGator

The weak spots, so you don't have to find them:
- About 600 MB per platform, and a running process holds about 1.5 GB.
- 90.6% (435 of 480) on held-out tests that are machine-written, not reviewed by people.
- English only. Not yet on Maven Central, NuGet, npm or PyPI; you fetch the prebuilt files with one command.
- After a first call of a few seconds, about 0.1 to 0.3 s per call on a laptop CPU.

The bit I think your readers would like: when it gets their case wrong, the training data and recipes are open, so they add an example and retrain instead of filing a ticket.

If it isn't a fit for Console, no reply needed. Thanks for reading.

Carl Free
https://ordinarydata.com/resume/
