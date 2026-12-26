#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///
"""Build data/meetings-v1.jsonl: lines from real meetings, labeled by people as questions, statements or rhetorical questions.

    uv run --no-project --script data/build_meetings.py --data FOLDER

Source, counts and limits: data/meetings-v1.md. Downloads the training and test meetings into FOLDER; a line that is also
in a test meeting is dropped. The same file comes out every time.
"""
import argparse
import hashlib
import json
import random
import re
import urllib.request
from collections import Counter
from pathlib import Path

COMMIT = "58006b32d4e36ca518e365899924cd56035466a2"
PAGE = "https://github.com/NathanDuran/MRDA-Corpus"
# Not the wording of code/meeting_questions.py, and written before any model was trained on them.
ASKS, REPLY = "Is somebody asking something here?", "Does the speaker expect a reply to this?"


def bare(text):
    return re.sub(r"\s+", " ", re.sub(r"[^\w' ]", " ", text)).strip().lower()


def read(folder, name):
    path = folder / f"mrda_{name}_{COMMIT[:7]}.txt"
    if not path.exists():
        folder.mkdir(parents=True, exist_ok=True)
        url = f"https://raw.githubusercontent.com/NathanDuran/MRDA-Corpus/{COMMIT}/mrda_data/{name}_set.txt"
        path.write_bytes(urllib.request.urlopen(url, timeout=60).read())
    return [line.split("|") for line in path.read_text(encoding="utf-8").splitlines()]


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--data", required=True, type=Path)
    ap.add_argument("--out", type=Path, default=Path(__file__).with_name("meetings-v1.jsonl"))
    a = ap.parse_args()
    seen = {bare(row[1]) for row in read(a.data, "test")}
    groups = {"question": [], "statement": [], "rhetorical": []}
    for number, (_, text, basic, general, _) in enumerate(read(a.data, "train"), 1):
        key = bare(text)
        if not 4 <= len(key.split()) <= 60 or key in seen:
            continue
        seen.add(key)
        kind = "rhetorical" if general == "qh" else "question" if basic == "Q" and general in ("qy", "qw", "qr", "qo") \
            else "statement" if basic == "S" and "?" not in text else None
        if kind:
            groups[kind].append((number, text))
    print("lines to draw from:", {k: len(v) for k, v in groups.items()})
    rng = random.Random(20261226)
    records = []
    for kind, count in (("question", 300), ("statement", 300), ("rhetorical", 150)):
        for order, (number, text) in enumerate(rng.sample(groups[kind], count)):
            # Half as a transcript without punctuation, half with it. Every question is as often yes as no:
            # "asking" has 300 questions against 300 statements, "reply" 300 against 150 statements and 150 rhetorical.
            content = bare(text) if order % 2 else " ".join(text.split())
            asked = [(ASKS, kind == "question")] if kind != "rhetorical" else []
            if kind != "statement" or order < 150:
                asked.append((REPLY, kind == "question"))
            place = int(hashlib.sha256(f"meetings-v1-{number}".encode()).hexdigest(), 16) % 10
            for question, yes in asked:
                records.append({
                    "schema_version": 1, "id": f"meetings-v1-{number}-{'asking' if question == ASKS else 'reply'}",
                    "group_id": f"meetings-v1-{number}", "content": content, "question": question, "criteria": None,
                    "task_family": "meeting_question", "source": "mrda", "source_row": f"train:{number}",
                    "provenance": {"type": "public_human_labeled_dataset", "dataset": "ICSI Meeting Recorder Dialog Act corpus",
                                   "page": PAGE, "revision": COMMIT, "created": "2026-12-26"},
                    "license": "CC-BY-4.0", "rationale": f"labeled a {kind}{' question' if kind == 'rhetorical' else ''} by people",
                    "review_status": "human_labeled_public", "split": {0: "validation", 1: "calibration"}.get(place, "train"),
                    "label": int(yes), "label_type": "binary"})
    records.sort(key=lambda r: r["id"])
    a.out.write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in records), encoding="utf-8")
    print(len(records), "records;", Counter(r["split"] for r in records), Counter((r["question"], r["label"]) for r in records))


if __name__ == "__main__":
    main()
