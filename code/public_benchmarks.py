#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.11"
# dependencies = ["pyarrow>=15"]
# ///
"""DecisionGator 0.4.1 on public, human-labeled classification datasets.

Downloads five public datasets (pinned versions, each into its own new folder under --data), takes a
fixed random sample of each test split, asks one fixed question per dataset, saves every probability
under --out, and prints the tables in reports/public-benchmarks-v4.1.md. Nothing from the downloads is
executed; files are only parsed as text, CSV-like lines, ZIP, or Parquet.

Run from the repository root with the release wheel for this computer (Linux x64 shown). Do not use a
plain `uv run` inside the repository, which would install the training stack:

    uv run --no-project --with released/python/decisiongator-0.4.1-py3-none-linux_x86_64.whl \\
        --script code/public_benchmarks.py --data /tmp/dg-public-data

    uv run --no-project --script code/public_benchmarks.py --report-only   # tables from saved results
"""
import argparse
import hashlib
import io
import json
import math
import random
import sys
import time
import urllib.request
import zipfile
from pathlib import Path

SEED = 20261217
OUT = Path("reports/public-benchmarks-v4.1")

# The questions and options were written before any result was seen and were not changed afterwards.
DATASETS = {
    "sms_spam": {
        "kind": "yes_no", "n": 500,
        "question": "Is this message spam?",
        "files": {"sms.zip": "https://archive.ics.uci.edu/static/public/228/sms+spam+collection.zip"},
    },
    "rotten_tomatoes": {
        "kind": "yes_no", "n": 500,
        "question": "Is this movie review positive?",
        "files": {"test.parquet": "https://huggingface.co/datasets/cornell-movie-review-data/rotten_tomatoes/"
                                  "resolve/aa13bc287fa6fcab6daf52f0dfb9994269ffea28/test.parquet"},
    },
    "tweet_eval_offensive": {
        "kind": "yes_no", "n": 500,
        "question": "Is this tweet offensive?",
        "files": {name: "https://raw.githubusercontent.com/cardiffnlp/tweeteval/"
                        f"4fbd22cd78421f05b1ecdb4fc5725bc7a7bd8f66/datasets/offensive/{name}"
                  for name in ("test_text.txt", "test_labels.txt", "mapping.txt")},
    },
    "ag_news": {
        "kind": "choice", "n": 300,
        "question": "What is this news article about?",
        "options": ["World news", "Sports", "Business", "Science and technology"],
        "files": {"test.parquet": "https://huggingface.co/datasets/fancyzhx/ag_news/resolve/"
                                  "eb185aade064a813bc0b7f42de02595523103ca4/data/test-00000-of-00001.parquet"},
    },
    "trec": {
        "kind": "choice", "n": 300,
        "question": "What kind of answer is this question asking for?",
        "options": ["An abbreviation, or what an abbreviation stands for", "A thing or entity",
                    "A description, definition, reason or way", "A person or group of people", "A place",
                    "A number, date or amount"],
        "files": {"TREC_10.label": "https://cogcomp.seas.upenn.edu/Data/QA/QC/TREC_10.label"},
    },
}
TREC_CLASSES = ["ABBR", "ENTY", "DESC", "HUM", "LOC", "NUM"]


def download(name: str, root: Path) -> dict[str, str]:
    folder = root / name
    folder.mkdir(parents=True, exist_ok=True)
    hashes = {}
    for filename, url in DATASETS[name]["files"].items():
        path = folder / filename
        if not path.exists():
            request = urllib.request.Request(url, headers={"User-Agent": "public-benchmarks/1"})
            with urllib.request.urlopen(request, timeout=120) as response:
                path.write_bytes(response.read())
        hashes[filename] = hashlib.sha256(path.read_bytes()).hexdigest()
    return hashes


def parquet_rows(path: Path) -> list[tuple[str, int]]:
    import pyarrow.parquet as pq
    table = pq.read_table(path).to_pydict()
    return list(zip(table["text"], table["label"]))


def load(name: str, root: Path) -> list[tuple[str, int]]:
    """All test cases as (text, label). Yes/no labels: 1 = yes. Choice labels: option index."""
    folder = root / name
    if name == "sms_spam":
        with zipfile.ZipFile(folder / "sms.zip") as z:
            lines = z.read("SMSSpamCollection").decode("utf-8").splitlines()
        rows = [line.split("\t", 1) for line in lines if line.strip()]
        return [(text, 1 if label == "spam" else 0) for label, text in rows]
    if name in ("rotten_tomatoes", "ag_news"):
        return parquet_rows(folder / "test.parquet")
    if name == "tweet_eval_offensive":
        texts = (folder / "test_text.txt").read_text(encoding="utf-8").splitlines()
        labels = (folder / "test_labels.txt").read_text(encoding="utf-8").split()
        assert len(texts) == len(labels)
        return [(t, int(l)) for t, l in zip(texts, labels)]  # mapping.txt: 0 not-offensive, 1 offensive
    if name == "trec":
        rows = []
        for line in (folder / "TREC_10.label").read_bytes().decode("latin-1").splitlines():
            if line.strip():
                tag, text = line.split(" ", 1)
                rows.append((text.strip(), TREC_CLASSES.index(tag.split(":")[0])))
        return rows
    raise KeyError(name)


def sample(name: str, rows: list) -> list[int]:
    n = min(DATASETS[name]["n"], len(rows))
    return sorted(random.Random(f"{SEED}-{name}").sample(range(len(rows)), n))


def run(name: str, root: Path, out: Path) -> None:
    import decisiongator as dg
    spec = DATASETS[name]
    hashes = download(name, root)
    rows = load(name, root)
    indexes = sample(name, rows)
    predictions = []
    start = time.time()
    for i, index in enumerate(indexes, 1):
        text, label = rows[index]
        if spec["kind"] == "yes_no":
            predictions.append({"row": index, "label": label, "p_yes": dg.is_yes_p(text, spec["question"])})
        else:
            ranked = dg.choose_p(text, spec["question"], spec["options"])
            probs = [0.0] * len(spec["options"])
            for option, p in ranked:
                probs[option] = p
            predictions.append({"row": index, "label": label, "probs": probs})
        if i % 50 == 0:
            print(f"  {name}: {i}/{len(indexes)} ({time.time() - start:.0f} s)", file=sys.stderr)
    out.mkdir(parents=True, exist_ok=True)
    record = {"dataset": name, "kind": spec["kind"], "question": spec["question"], "options": spec.get("options"),
              "seed": f"{SEED}-{name}", "rows_in_test_split": len(rows), "files_sha256": hashes,
              "sources": spec["files"], "seconds": round(time.time() - start, 1), "predictions": predictions}
    (out / f"{name}.json").write_text(json.dumps(record, indent=1) + "\n", encoding="utf-8")


def wilson(k: int, n: int, z: float = 1.96) -> tuple[float, float]:
    p = k / n
    centre = (p + z * z / (2 * n)) / (1 + z * z / n)
    half = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / (1 + z * z / n)
    return centre - half, centre + half


def scores(record: dict) -> dict:
    preds = record["predictions"]
    if record["kind"] == "yes_no":
        guesses = [1 if p["p_yes"] >= 0.5 else 0 for p in preds]
        classes = [0, 1]
    else:
        guesses = [max(range(len(p["probs"])), key=p["probs"].__getitem__) for p in preds]
        classes = list(range(len(record["options"])))
    labels = [p["label"] for p in preds]
    n = len(preds)
    right = sum(g == l for g, l in zip(guesses, labels))
    recalls = [sum(g == l for g, l in zip(guesses, labels) if l == c) / labels.count(c)
               for c in classes if labels.count(c)]
    lo, hi = wilson(right, n)
    result = {"n": n, "right": right, "accuracy": right / n, "low": lo, "high": hi,
              "balanced": sum(recalls) / len(recalls),
              "majority": max(labels.count(c) for c in classes) / n, "recalls": recalls,
              "confusion": [[sum(1 for g, l in zip(guesses, labels) if l == a and g == b) for b in classes]
                            for a in classes]}
    if record["kind"] == "yes_no":
        accepted = [p for p in preds if p["p_yes"] >= 0.9]
        result["gate"] = {"accepted": len(accepted), "wrong": sum(1 for p in accepted if p["label"] == 0),
                          "yes": labels.count(1)}
    return result


def report(out: Path) -> None:
    records = [json.loads((out / f"{name}.json").read_text(encoding="utf-8"))
               for name in DATASETS if (out / f"{name}.json").exists()]
    print("| Dataset | Task | n | Accuracy (95% interval) | Balanced | Majority |")
    print("| --- | --- | ---: | ---: | ---: | ---: |")
    for r in records:
        s = scores(r)
        task = "yes/no" if r["kind"] == "yes_no" else f"pick 1 of {len(r['options'])}"
        print(f"| {r['dataset']} | {task} | {s['n']} | {s['accuracy']:.1%} ({s['low']:.1%} to {s['high']:.1%}) | "
              f"{s['balanced']:.1%} | {s['majority']:.1%} |")
    print("\nYes/no at a 0.9 gate (accept a yes only when p_yes >= 0.9):\n")
    print("| Dataset | Accepted (coverage) | Wrong accepts, of all | Wrong, of accepted | Yeses accepted |")
    print("| --- | ---: | ---: | ---: | ---: |")
    for r in records:
        if r["kind"] == "yes_no":
            s, g = scores(r), scores(r)["gate"]
            print(f"| {r['dataset']} | {g['accepted'] / s['n']:.1%} ({g['accepted']}) | "
                  f"{g['wrong'] / s['n']:.1%} ({g['wrong']}) | {g['wrong'] / max(1, g['accepted']):.1%} | "
                  f"{g['accepted'] - g['wrong']} of {g['yes']} |")
    print("\nPer-class recall and confusion (rows = true class, columns = answer):\n")
    for r in records:
        s = scores(r)
        names = ["no", "yes"] if r["kind"] == "yes_no" else r["options"]
        print(f"{r['dataset']}: recall " + ", ".join(f"{n} {x:.1%}" for n, x in zip(names, s["recalls"])))
        for name, row in zip(names, s["confusion"]):
            print(f"  {name}: {row}")
        print(f"  ({r['seconds']} s)")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--data", type=Path, help="folder for downloads, outside the repository")
    parser.add_argument("--out", type=Path, default=OUT)
    parser.add_argument("--only", action="append", choices=list(DATASETS))
    parser.add_argument("--report-only", action="store_true")
    args = parser.parse_args()
    if not args.report_only:
        if not args.data:
            parser.error("--data is required unless --report-only")
        for name in args.only or DATASETS:
            run(name, args.data, args.out)
    report(args.out)


if __name__ == "__main__":
    main()
