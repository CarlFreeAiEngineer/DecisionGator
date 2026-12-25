#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///
"""Does it still answer well when there is more to read? The same contract questions on a short and a long piece.

    uv run --no-project --script code/contracts_test.py --package FOLDER --out FILE.json   (about 15 minutes on 6 cores)

FOLDER holds a copy of the installed `decisiongator` package whose bundle manifest.json says "max_tokens": 512 (see
code/long_input_test.py). Data: data/contracts-v1-test.jsonl, built by data/build_contracts.py. The rows are shuffled
and every answer is saved as it comes, so a stopped run goes on where it was.
"""
import argparse
import json
import random
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def summary(rows):
    pairs = {}
    for r in rows:
        case, size = r["id"].rsplit("-", 1)
        pairs.setdefault(case, {})[size] = r
    pairs = [p for p in pairs.values() if len(p) == 2]
    print(f"{len(pairs)} cases answered at both sizes\n")
    print("| Piece | Right | Yes found | No found | Yes at 0.9 | of them wrong | Seconds each |")
    print("| --- | ---: | ---: | ---: | ---: | ---: | ---: |")
    good = {}
    for size in ("short", "long"):
        part = [p[size] for p in pairs]
        ok = [(r["p"] >= .5) == bool(r["label"]) for r in part]
        good[size] = ok
        yes, sure = sum(r["label"] for r in part), [r for r in part if r["p"] >= .9]
        print(f"| {size} | {sum(ok)} of {len(ok)} ({sum(ok) / len(ok):.1%}) | {sum(o for o, r in zip(ok, part) if r['label'])} of {yes} "
              f"| {sum(o for o, r in zip(ok, part) if not r['label'])} of {len(part) - yes} | {len(sure)} | {sum(1 - r['label'] for r in sure)} "
              f"| {sum(r['seconds'] for r in part) / len(part):.1f} |")
    print(f"\nright only when short: {sum(a and not b for a, b in zip(good['short'], good['long']))}, "
          f"right only when long: {sum(b and not a for a, b in zip(good['short'], good['long']))}")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--package", type=Path)
    ap.add_argument("--out", type=Path, required=True)
    a = ap.parse_args()
    done = json.loads(a.out.read_text(encoding="utf-8")) if a.out.exists() else []
    if a.package:
        sys.path.insert(0, str(a.package.resolve()))
        import decisiongator as dg
        if not Path(dg.__file__).is_relative_to(a.package.resolve()):
            raise SystemExit(f"loaded {dg.__file__}, not the copy")
        rows = [json.loads(line) for line in (ROOT / "data/contracts-v1-test.jsonl").read_text(encoding="utf-8").splitlines()]
        cases = {}
        for r in rows:
            cases.setdefault(r["id"].rsplit("-", 1)[0], []).append(r)
        order = sorted(cases)
        random.Random(1225).shuffle(order)
        have = {r["id"] for r in done}
        for r in (r for case in order for r in cases[case] if r["id"] not in have):
            start = time.perf_counter()
            p = dg.is_yes_p(r["content"], r["question"])
            done.append({"id": r["id"], "label": r["label"], "mark": r["rationale"].split(": ")[1], "p": round(p, 4),
                         "seconds": round(time.perf_counter() - start, 2)})
            a.out.write_text(json.dumps(done, indent=0) + "\n", encoding="utf-8")
    summary(done)


if __name__ == "__main__":
    main()
