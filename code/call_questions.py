#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.10"
# dependencies = []
# ///
"""16 call-style lines for an "is this a real question?" gate (r/ollama, 2026-12-18).
Run: uv run --no-project --with released/python/decisiongator-0.4.1-py3-none-linux_x86_64.whl --script code/call_questions.py [criteria-json]
Expected first column: True, False, or None when arguable. Results 2026-12-18: marketing/README.md, Lessons."""
from decisiongator import is_yes_p
import time
import sys
import json
C = json.loads(sys.argv[1]) if len(sys.argv)>1 else None
Q = "Is the speaker asking a real question that expects an answer?"
cases = [
 ("How long is our runway right now?", True),
 ("What did we spend on ads last quarter?", True),
 ("Can you send me the Q3 numbers after the call?", True),
 ("Do you know when the contract renews?", True),
 ("our runway is about eighteen months", False),
 ("Can you hear me?", False),
 ("I wonder if the runway got extended.", None),
 ("Who knows, right?", False),
 ("Why would anyone do that, honestly.", False),
 ("So, how are we all doing today? Great, let's get started.", False),
 ("Let me just share my screen.", False),
 ("And the question is, what do we do next. Well, we hire.", False),
 ("Is it me, or is it cold in here?", False),
 ("Sorry, you're on mute.", False),
 ("Any idea what the churn was in November?", True),
 ("I was wondering whether you could tell me the burn rate.", True),
]
for text, want in cases:
    t=time.time(); r = round(is_yes_p(text, Q, C),2) if C else round(is_yes_p(text, Q),2); dt=time.time()-t
    print(f"{str(want):5} {r!s:5} {dt:4.2f}s  {text}")
