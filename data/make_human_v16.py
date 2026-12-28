#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///
"""Write data/human-v16.jsonl: data/human-v7.jsonl without the Measuring Hate Speech records.

    uv run --no-project --script data/make_human_v16.py

Records are copied byte for byte (ids keep their prefixes), in the same order. Why: human-v16.md.
"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
DROP = {"measuring_hate_speech"}

kept, dropped = [], 0
for line in (HERE / "human-v7.jsonl").read_text(encoding="utf-8").splitlines(keepends=True):
    if not line.strip():
        continue
    if json.loads(line)["source"] in DROP:
        dropped += 1
    else:
        kept.append(line)
(HERE / "human-v16.jsonl").write_text("".join(kept), encoding="utf-8", newline="")
print(f"human-v16.jsonl: {len(kept)} records kept, {dropped} dropped ({', '.join(sorted(DROP))})")
