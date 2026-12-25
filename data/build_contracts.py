#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.11"
# dependencies = ["tokenizers==0.21.4"]
# ///
"""Build yes/no questions about pieces of real contracts, each asked of a short and a long piece of the same contract.

    uv run --no-project --script data/build_contracts.py --data FOLDER --tokenizer PATH/tokenizer.json

Source: ContractNLI (Koreeda and Manning, 2021; CC BY 4.0), 607 non-disclosure agreements in which people marked, for
17 statements, whether the agreement says so, says the opposite or does not mention it, and which sentences show it.
Each case gives two records: a piece of up to 200 tokens and one of 300 to 440, with the same proof inside, so the only
difference is how much else there is to read. A "no" is a contract that says the opposite (proof inside) or never
mentions it (then the piece is the one that shares most words with the question, not an easy random one). Every
question has as many yes as no cases, so the question alone gives nothing away. Contracts are not shared between
train and test (the dataset's own split). Writes contracts-v1-train.jsonl and contracts-v1-test.jsonl beside this file.
"""
import argparse
import hashlib
import json
import random
import re
import urllib.request
import zipfile
from pathlib import Path

URL = "https://stanfordnlp.github.io/contract-nli/resources/contract-nli.zip"
SHA256 = "e03fc77bbf8b53e2976a250e81d8a294bc3d5e5fb014521e477dee9340d6287b"
HERE = Path(__file__).resolve().parent
SHORT, LONG = (60, 200), (300, 440)  # tokens in the piece, question not counted
PER_CONTRACT = {"train": 4, "test": 3}
PER_ANSWER = {"train": 25, "test": 5}  # yes cases, and as many no cases, for each question
# Written before any result was seen.
QUESTIONS = {
    "nda-1": "Does the text say that confidential information must be marked or identified as confidential?",
    "nda-3": "Does the text say that information told by word of mouth can be confidential?",
    "nda-4": "Does the text forbid using the confidential information for any other purpose?",
    "nda-5": "Does the text allow the receiving party to share the information with its own employees?",
    "nda-7": "Does the text allow the receiving party to share the information with outside people such as advisors?",
    "nda-8": "Must the receiving party tell the other side if the law forces it to disclose the information?",
    "nda-10": "Does the text forbid telling others that this agreement or its negotiations exist?",
    "nda-11": "Does the text forbid reverse engineering?",
    "nda-12": "Does the text allow the receiving party to develop similar information independently?",
    "nda-13": "Does the text allow the receiving party to get similar information from someone else?",
    "nda-15": "Does the text say that the agreement gives the receiving party no rights to the information?",
    "nda-16": "Must the information be destroyed or returned when the agreement ends?",
    "nda-17": "Does the text allow the receiving party to make copies of the information?",
    "nda-18": "Does the text forbid hiring away or soliciting the other side's people?",
    "nda-19": "Do some duties continue after the agreement ends?",
    "nda-20": "Does the text allow the receiving party to keep some of the information after returning or destroying the rest?",
}
WORD = re.compile(r"[a-z]{4,}")


def part_of(doc_id):
    """The whole contract goes to one of the three parts retrain.py wants: 80% train, 10% validation, 10% calibration."""
    n = int(hashlib.sha256(f"contracts-v1/{doc_id}".encode()).hexdigest(), 16) % 10
    return {0: "validation", 1: "calibration"}.get(n, "train")


def words(text):
    return {w[:6] for w in WORD.findall(text.lower())}


def widen(sizes, first, last, low, high, rng):
    """Add whole sentences around first..last, on random sides, until the piece has a random size in low..high."""
    total, goal = sum(sizes[first:last + 1]), rng.randint(low + (high - low) // 2, high)
    if total > high:
        return None
    open_sides = {"left", "right"}
    while open_sides and total < goal:
        side = rng.choice(sorted(open_sides))
        i = first - 1 if side == "left" else last + 1
        if not 0 <= i < len(sizes) or total + sizes[i] > high:
            open_sides.discard(side)
            continue
        total += sizes[i]
        first, last = (i, last) if side == "left" else (first, i)
    return (first, last, total) if total >= low else None


def cases(split, documents, labels, count, seen):
    rng = random.Random(20261225)
    found = {(q, y): [] for q in QUESTIONS for y in (0, 1)}
    for doc in documents:
        text = doc["text"]
        parts = [text[a:b] for a, b in doc["spans"]]
        sizes = count(parts)
        for q, mark in doc["annotation_sets"][0]["annotations"].items():
            if q not in QUESTIONS:
                continue
            if mark["choice"] == "NotMentioned":
                aim = words(QUESTIONS[q] + " " + labels[q]["hypothesis"])
                best = max(range(len(parts)), key=lambda i: (len(aim & words(parts[i])), -i))
                first = last = best
            else:
                first, last = min(mark["spans"]), max(mark["spans"])
            short = widen(sizes, first, last, *SHORT, rng)
            long = short and widen(sizes, short[0], short[1], *LONG, rng)
            if long:
                pieces = [" ".join(text[doc["spans"][a][0]:doc["spans"][b][1]].split()) for a, b, _ in (short, long)]
                if any(p in seen for p in pieces):  # contracts copy each other's wording
                    continue
                seen.update(pieces)
                found[q, int(mark["choice"] == "Entailment")].append((doc["id"], mark["choice"], pieces))
    used, out = {}, []
    for q in sorted(QUESTIONS, key=lambda q: min(len(found[q, 0]), len(found[q, 1]))):  # rarest first
        chosen = {}
        for y in (0, 1):
            rng.shuffle(found[q, y])
            found[q, y].sort(key=lambda c: (c[1] == "NotMentioned", used.get(c[0], 0)))  # said the opposite first
            chosen[y] = [c for c in found[q, y] if used.get(c[0], 0) < PER_CONTRACT[split]][:PER_ANSWER[split]]
        n = min(map(len, chosen.values()))
        for y in (0, 1):
            for doc_id, choice, pieces in chosen[y][:n]:
                used[doc_id] = used.get(doc_id, 0) + 1
                for size, piece in zip(("short", "long"), pieces):
                    out.append({
                        "schema_version": 1, "id": f"contracts-v1-{split}-{doc_id}-{q}-{size}",
                        "group_id": f"contracts-v1-{split}-{doc_id}", "content": piece, "question": QUESTIONS[q],
                        "criteria": None, "label": y, "label_type": "binary", "task_family": f"contract_{size}",
                        "source": "contract_nli", "source_row": f"{doc_id}/{q}",
                        "provenance": {"type": "public_human_labeled_dataset", "dataset": "contract_nli",
                                       "page": "https://stanfordnlp.github.io/contract-nli/", "revision": SHA256,
                                       "created": "2026-12-25"},
                        "license": "CC-BY-4.0", "rationale": f"ContractNLI: {choice}",
                        "review_status": "human_labeled_public",
                        "split": "test" if split == "test" else part_of(doc_id)})
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--data", type=Path, required=True)
    ap.add_argument("--tokenizer", required=True)
    a = ap.parse_args()
    from tokenizers import Tokenizer
    tok = Tokenizer.from_file(a.tokenizer)
    tok.no_truncation()
    tok.no_padding()
    file = a.data / "contract-nli.zip"
    if not file.exists():
        a.data.mkdir(parents=True, exist_ok=True)
        urllib.request.urlretrieve(URL, file)
    if hashlib.sha256(file.read_bytes()).hexdigest() != SHA256:
        raise SystemExit(f"{file} is not the pinned version")
    with zipfile.ZipFile(file) as z:
        seen = set()
        for split in ("test", "train"):  # test first, so that no training piece repeats one
            d = json.loads(z.read(f"contract-nli/{split}.json"))
            rows = cases(split, d["documents"], d["labels"],
                         lambda parts: [len(e.ids) for e in tok.encode_batch(parts, add_special_tokens=False)], seen)
            out = HERE / f"contracts-v1-{split}.jsonl"
            out.write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows), encoding="utf-8")
            for size in ("short", "long"):
                part = [r for r in rows if r["id"].endswith(size)]
                n = [len(tok.encode(r["content"], r["question"]).ids) for r in part]
                print(f"{split} {size}: {len(part)} records, {sum(r['label'] for r in part)} yes, "
                      f"{len({r['group_id'] for r in part})} contracts, tokens {min(n)} to {max(n)}, mean {sum(n) / len(n):.0f}, "
                      f"no by the opposite {sum('Contradiction' in r['rationale'] for r in part)}")


if __name__ == "__main__":
    main()
