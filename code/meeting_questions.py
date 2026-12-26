#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///
"""Can it tell, in a live call, that somebody just asked something? Real meeting speech, labeled by people.

    uv run --no-project --script code/meeting_questions.py --data FOLDER --package FOLDER --out FILE.json
    uv run --no-project --script code/meeting_questions.py --data FOLDER --out FILE.json     (only the summary)

Data: the ICSI Meeting Recorder Dialog Act corpus (Shriberg and others, 2004; CC BY 4.0), the test meetings of
github.com/NathanDuran/MRDA-Corpus, downloaded into --data. --package holds the installed `decisiongator` package.
Drawn with a fixed seed from utterances of four words or more: 150 questions that want an answer, 150 statements,
and every rhetorical question. The model reads them as a live speech-to-text would give them, without punctuation.
The questions and the word rule were written before anything was scored. Every answer is saved as it comes.
"""
import argparse
import json
import random
import re
import sys
import time
import urllib.request
from pathlib import Path

URL = "https://raw.githubusercontent.com/NathanDuran/MRDA-Corpus/master/mrda_data/test_set.txt"
ASKS = {"asking": "Is the speaker asking a question?",
        "wants_answer": "Is the speaker asking something that needs an answer?"}
# The word search: starts like a question (after filler words), or ends with a tag such as "right".
FILLER = r"(?:(?:so|and|but|well|uh|um|oh|okay|ok|yeah|i mean|you know|now|then|or)\s+)*"
RULE = re.compile(rf"^{FILLER}(?:who|what|when|where|why|how|which|whose|is|are|was|were|do|does|did|can|could|will|would|"
                  r"should|shall|have|has|had|am|isn't|aren't|don't|doesn't|didn't|can't|couldn't|won't|wouldn't)\b"
                  r"|\b(?:right|or not|or what|isn't it|don't you|doesn't it)$")


def sample(folder: Path):
    path = folder / "mrda_test.txt"
    if not path.exists():
        folder.mkdir(parents=True, exist_ok=True)
        path.write_bytes(urllib.request.urlopen(URL, timeout=60).read())
    groups, seen = {"question": [], "statement": [], "rhetorical": []}, set()
    for line in path.read_text(encoding="utf-8").splitlines():
        speaker, text, basic, general, full = line.split("|")
        bare = re.sub(r"\s+", " ", re.sub(r"[^\w' ]", " ", text)).strip().lower()
        if len(bare.split()) < 4 or bare in seen:
            continue
        seen.add(bare)
        kind = "rhetorical" if general == "qh" else "question" if general in ("qy", "qw", "qr", "qo") and basic == "Q" \
            else "statement" if basic == "S" else None
        if kind:
            groups[kind].append({"text": text, "bare": bare, "kind": kind})
    print({k: len(v) for k, v in groups.items()}, "utterances of four words or more")
    rng = random.Random(1226)
    rows = [r for kind in ("question", "statement") for r in rng.sample(groups[kind], 150)] + groups["rhetorical"]
    rng.shuffle(rows)
    return [dict(r, n=i) for i, r in enumerate(rows)]


def summary(rows):
    print("\n| Asked how | Questions caught | False alarms on statements | Rhetorical questions let through |\n| --- | ---: | ---: | ---: |")
    ways = {"question mark, typed by a person": lambda r: "?" in r["text"], "word rule, no AI": lambda r: bool(RULE.search(r["bare"]))}
    for name, question in ASKS.items():
        for cut in (.5, .9):
            ways[f'"{question}" at {cut}'] = lambda r, name=name, cut=cut: r[name] >= cut
    for label, says in ways.items():
        cells = []
        for kind in ("question", "statement", "rhetorical"):
            part = [r for r in rows if r["kind"] == kind and (not label.startswith('"') or all(k in r for k in ASKS))]
            cells.append(f"{sum(says(r) for r in part)} of {len(part)}")
        print(f"| {label} | " + " | ".join(cells) + " |")
    spent = sorted(r["seconds"] / len(ASKS) for r in rows if "seconds" in r)
    if spent:
        print(f"\nmedian {spent[len(spent) // 2]:.2f} s a question")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--data", type=Path, required=True)
    ap.add_argument("--package", type=Path)
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--limit", type=int, help="stop after this many, for a quick trial")
    a = ap.parse_args()
    rows = sample(a.data)
    if a.out.exists():
        done = {r["n"]: r for r in json.loads(a.out.read_text(encoding="utf-8"))}
        rows = [done.get(r["n"], r) for r in rows]
    if a.package:
        sys.path.insert(0, str(a.package.resolve()))
        import decisiongator as dg
        for r in [r for r in rows if "seconds" not in r][:a.limit]:
            start = time.perf_counter()
            for name, question in ASKS.items():
                r[name] = round(dg.is_yes_p(r["bare"], question), 4)
            r["seconds"] = round(time.perf_counter() - start, 2)
            a.out.write_text(json.dumps([x for x in rows if "seconds" in x], indent=0) + "\n", encoding="utf-8")
    summary(rows)


if __name__ == "__main__":
    main()
