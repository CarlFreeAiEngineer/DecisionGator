#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.11"
# dependencies = ["pyarrow>=15", "tokenizers>=0.15,<1"]
# ///
"""Build data/reviews-v1.jsonl: human-labeled review sentences, liked or not, from products, films and restaurants.

Source and counts: data/reviews-v1.md. Uses the filters of build_human.py: a sentence that equals, or shares a run
of 8 words with, one of the five held-out public test sets (Rotten Tomatoes among them) is dropped.

    uv run --no-project --script data/make_reviews_v1.py --data /tmp/dg-human-data
"""
import argparse
import json
import random
import zipfile
from collections import Counter
from pathlib import Path

import build_human as bh

NAME = "uci_sentiment"
TEXTS_PER_SITE = 200  # half liked, half not; each gives one yes and one no record
bh.DATASETS[NAME] = {
    "license": "CC-BY-4.0", "page": "https://archive.ics.uci.edu/dataset/331/sentiment+labelled+sentences",
    "revision": "UCI static file, pinned by sha256 only",
    "files": {"sentences.zip": (
        "https://archive.ics.uci.edu/static/public/331/sentiment+labelled+sentences.zip",
        "afc26626d710899948693e1a61405dce197f57ffa719fa1130d346b4cc095343")},
}
# Not the public benchmark's wording ("Is this movie review positive?"), and written before any scoring.
bh.PAIR_QUESTIONS[NAME] = ("Does the reviewer speak well of it?", "Does the reviewer speak badly of it?")


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--data", required=True, type=Path)
    ap.add_argument("--test-data", type=Path, default=Path("/tmp/dg-public-data"))
    ap.add_argument("--out", type=Path, default=Path(__file__).with_name("reviews-v1.jsonl"))
    args = ap.parse_args()
    for filename, (url, sha) in bh.DATASETS[NAME]["files"].items():
        path = bh.fetch(args.data / NAME, filename, url, sha)
    overlap = bh.Overlap(bh.load_test_texts(args.test_data))
    pool = bh.Pool(NAME, overlap)
    with zipfile.ZipFile(path) as z:
        for site in ("amazon_cells", "imdb", "yelp"):
            text = z.read(f"sentiment labelled sentences/{site}_labelled.txt").decode("utf-8")
            for number, line in enumerate(text.split("\n"), 1):
                if "\t" in line:
                    sentence, label = line.rsplit("\t", 1)
                    pool.add(f"{site}:{number}", [" ".join(sentence.split())], label=int(label), site=site,
                             why="labeled " + ("positive" if int(label) else "negative") + " by people")
    items = pool.finish()
    chosen = []
    for site in ("amazon_cells", "imdb", "yelp"):
        own = [i for i in items if i["site"] == site]
        chosen += bh.balanced([i for i in own if i["label"]], [i for i in own if not i["label"]], TEXTS_PER_SITE,
                              random.Random(f"{bh.SEED}-{NAME}-{site}"))
    records = bh.pair_records(NAME, NAME, chosen, NAME, lambda i: i["texts"][0], family="review_opinion")
    for r in records:
        r["id"], r["group_id"] = (r[k].replace("human-v5-", "reviews-v1-") for k in ("id", "group_id"))
        r["provenance"]["created"] = "2026-12-23"
    records, too_long = bh.fit_length(records)
    records.sort(key=lambda r: r["id"])
    args.out.write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in records), encoding="utf-8")
    print(dict(bh.STATS[NAME]), "too long:", too_long, "splits:", Counter(r["split"] for r in records),
          "yes:", sum(r["label"] for r in records), "of", len(records))


if __name__ == "__main__":
    main()
