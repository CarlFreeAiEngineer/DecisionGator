#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.11"
# ///
"""Record real answers from a released version, for the page to show before a visitor runs anything.

    uv run --with released/python/decisiongator-<version>-<platform>.whl code/record_answers.py

Prints JSON: each example with the answer and probability the library really gave.
Never edit or round the output by hand; run this again for each release.
"""
import datetime
import json
from importlib.metadata import version

from decisiongator import choose_p, is_yes_p

YES_NO = [
    ("Any chance I could come in next Tuesday?", "Is this person asking for an appointment?"),
    ("Thanks, that fixed it. You can close the ticket.", "Is this person asking for an appointment?"),
    ("I was charged twice for the same order and nobody answers my emails.", "Is this customer angry?"),
    ("Please stop sending me these newsletters.", "Does this person want to unsubscribe?"),
    ("The package arrived a day early, great service!", "Is this a complaint?"),
]
PICK = [
    ("Any chance I could get a discount if we buy 50 licenses?", "Which team should handle this message?",
     ["support", "billing", "sales"]),
]

out = {"version": version("decisiongator"), "date": datetime.date.today().isoformat(), "yes_no": [], "pick": []}
for text, q in YES_NO:
    p = is_yes_p(text, q)
    out["yes_no"].append({"text": text, "question": q, "answer": p >= 0.5, "p": round(p, 4)})
for text, q, opts in PICK:
    ranked = choose_p(text, q, opts)
    out["pick"].append({"text": text, "question": q, "options": opts,
                        "answer": opts[ranked[0][0]], "ranked": [[opts[i], round(p, 4)] for i, p in ranked]})
print(json.dumps(out, indent=1))
