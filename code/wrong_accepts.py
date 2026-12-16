#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.10"
# ///
"""How often DecisionGator is confidently wrong: wrong accepts at a gate, and calibration.

Reads the saved held-out predictions of one release (no model is run) and prints, for each gate
(accept a yes only when p_yes >= gate): the share of cases accepted, the wrong accepts as a share of
all cases and of the accepted ones, and the true yeses left below the gate. Then a reliability table
(predicted probability against the real share of yes) and the expected calibration error.

    uv run --script code/wrong_accepts.py                  # reports/v4.1, the 480-case new test
    uv run --script code/wrong_accepts.py reports/v4.1 v4test fresh-test old-test spam-test email-test
"""
import json
import sys
from pathlib import Path

GATES = (0.5, 0.8, 0.9, 0.95, 0.98, 0.99)


def load(folder: Path, names: list[str]) -> list[tuple[float, int]]:
    rows = []
    for name in names:
        for p in json.loads((folder / f"{name}.json").read_text(encoding="utf-8"))["predictions"]:
            if "p_yes" in p and p.get("label") in (0, 1):
                rows.append((float(p["p_yes"]), int(p["label"])))
    return rows


def main() -> None:
    folder = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("reports/v4.1")
    names = sys.argv[2:] or ["v4test"]
    rows = load(folder, names)
    n, yes = len(rows), sum(l for _, l in rows)
    print(f"{folder} {' '.join(names)}: {n} cases, {yes} yes\n")
    print("| Gate | Accepted | Wrong accepts, of all | Wrong, of accepted | Yeses below the gate |")
    print("| ---: | ---: | ---: | ---: | ---: |")
    for g in GATES:
        acc = [(p, l) for p, l in rows if p >= g]
        wrong = sum(1 for _, l in acc if l == 0)
        missed = sum(1 for p, l in rows if l == 1 and p < g)
        print(f"| {g} | {len(acc)/n:.1%} ({len(acc)}) | {wrong/n:.2%} ({wrong}) | "
              f"{wrong/max(1, len(acc)):.2%} | {missed} of {yes} |")
    print("\n| p_yes | Cases | Mean p_yes | Share really yes |")
    print("| --- | ---: | ---: | ---: |")
    edges = [i / 10 for i in range(11)]
    ece = 0.0
    for lo, hi in zip(edges, edges[1:]):
        b = [(p, l) for p, l in rows if lo <= p < hi or (hi == 1.0 and p == 1.0)]
        if b:
            mp, fy = sum(p for p, _ in b) / len(b), sum(l for _, l in b) / len(b)
            ece += len(b) / n * abs(mp - fy)
            print(f"| {lo:.1f} to {hi:.1f} | {len(b)} | {mp:.3f} | {fy:.3f} |")
    print(f"\nExpected calibration error: {ece:.3f}")


if __name__ == "__main__":
    main()
