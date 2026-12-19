#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///
"""Write data/human-v6.jsonl: data/human-v5.jsonl without the YouTube Spam Collection records.

    uv run --no-project --script data/make_human_v6.py

Records are copied byte for byte (ids keep their human-v5 prefix), in the same order. See human-v6.md.
"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
DROP = {"youtube_spam"}

kept, dropped = [], 0
for line in (HERE / "human-v5.jsonl").read_text(encoding="utf-8").splitlines(keepends=True):
    if not line.strip():
        continue
    if json.loads(line)["source"] in DROP:
        dropped += 1
    else:
        kept.append(line)
(HERE / "human-v6.jsonl").write_text("".join(kept), encoding="utf-8", newline="")
print(f"human-v6.jsonl: {len(kept)} records kept, {dropped} dropped ({', '.join(sorted(DROP))})")
