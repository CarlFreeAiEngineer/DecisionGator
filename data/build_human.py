#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.11"
# dependencies = ["pyarrow>=15", "tokenizers>=0.15,<1"]
# ///
"""Build data/human-v5.jsonl: training records made from public, human-labeled datasets.

Plan: specs/retraining-human-data.md. Description, licenses and counts: data/human-v5.md.

Downloads PINNED versions (exact revision URLs, each file checked against a sha256) of eight datasets, each into
its own folder under --data, parses them as text, CSV, ZIP, TAR (read in memory, nothing extracted or executed)
or Parquet, drops every text that overlaps one of the five held-out public test sets (SMS Spam, Rotten Tomatoes,
TweetEval offensive, AG News test, TREC test), samples with fixed seeds, and writes records in the same format as
data/plain-questions.jsonl (yes/no, label_type "binary") and data/choices-v2.jsonl (label_type "choice"), each
also carrying source, license and source_row. Do not run plain `uv run` inside the repository (it would install
the training stack):

    uv run --no-project --script data/build_human.py --data /tmp/dg-human-data
"""
import argparse
import csv
import hashlib
import io
import json
import random
import re
import sys
import tarfile
import urllib.request
import zipfile
from collections import Counter, defaultdict
from pathlib import Path

SEED = 20261218
CREATED = "2026-12-18"
OUT = Path(__file__).resolve().parent / "human-v5.jsonl"
SPLITS = (("train", 0.8), ("validation", 0.1), ("calibration", 0.1))
MAX_CHARS = 600          # longer texts are skipped (the model reads at most 256 tokens)
MIN_CHARS = 12
TEXTS_PER_DATASET = 1000  # yes/no: 1000 texts -> 2000 rows (a yes and a no question each), half yes, half no
CHOOSE_PER_DATASET = 300  # choose: records, each becomes 6 to 8 rows in the pipeline (about 2,100 rows)
WANLI_ROWS = 2000         # one question per row (premises are almost all unique, so no pairs)
OPTIONS_MIN, OPTIONS_MAX = 6, 8
NONE_OPTION = "None of these"
OVERLAP_RUN = 8           # words

# ---- The questions. Written before any result was seen; not to be changed after scoring. -------------------------
# Each pair is (question whose answer is yes for the positive class, question whose answer is yes for the negative
# class), so every text gets one yes record and one no record.
PAIR_QUESTIONS = {
    "civil_comments": ("Is this comment toxic?", "Is this comment civil and respectful?"),
    "mhs_insult": ("Does this comment insult someone?", "Is this comment free of insults?"),
    "mhs_hate": ("Is this comment hate speech?", "Is this comment free of hate speech?"),
    "youtube_spam": ("Is this comment spam?", "Is this comment a normal reaction from a viewer, not an advertisement?"),
    "paws": ("Do the two sentences mean the same thing?", "Do the two sentences mean different things?"),
}
PAIR_CRITERIA = {  # per dataset: (criteria for the first question, criteria for the second)
    "paws": (
        {"yes": "The second sentence says the same thing as the first, even if the words or their order differ.",
         "no": "The second sentence changes the meaning, for example by swapping who does what, "
               "even if it uses nearly the same words."},
        {"yes": "The second sentence changes the meaning, for example by swapping who does what, "
                "even if it uses nearly the same words.",
         "no": "The second sentence says the same thing as the first, even if the words or their order differ."},
    ),
}
WANLI_QUESTION = 'Does the text say that "{hypothesis}"?'
CHOOSE_QUESTIONS = {
    "clinc150": "What does the user want?",
    "banking77": "Which kind of banking request is this?",
    "massive": "What does the user want the assistant to do?",
}

# ---- Pinned sources. ---------------------------------------------------------------------------------------------
HF = "https://huggingface.co/datasets"
DATASETS = {
    "civil_comments": {
        "license": "CC0-1.0", "page": f"{HF}/google/civil_comments",
        "revision": "f2970eb3a55777454c94069077cc8d9b5866312d",
        "files": {"validation.parquet": (
            f"{HF}/google/civil_comments/resolve/f2970eb3a55777454c94069077cc8d9b5866312d/data/"
            "validation-00000-of-00001.parquet",
            "2e0eb65474e7e1290df8689fc93eea783160c898c09ae15382c0a9662367bd03")},
    },
    "measuring_hate_speech": {
        "license": "CC-BY-4.0", "page": f"{HF}/ucberkeley-dlab/measuring-hate-speech",
        "revision": "5468f6e118396646b02a2f691e771f6b6d9502ea",
        "files": {"train.parquet": (
            f"{HF}/ucberkeley-dlab/measuring-hate-speech/resolve/5468f6e118396646b02a2f691e771f6b6d9502ea/data/"
            "train-00000-of-00001.parquet",
            "0d65ce8cfb857f5db90e74ce295067bba7473fe12115715f9dd18d2a5f87e976")},
    },
    "youtube_spam": {
        "license": "CC-BY-4.0", "page": "https://archive.ics.uci.edu/dataset/380/youtube+spam+collection",
        "revision": "UCI static file, pinned by sha256 only",
        "files": {"youtube.zip": (
            "https://archive.ics.uci.edu/static/public/380/youtube+spam+collection.zip",
            "bd6182891adb3cfc8334b82c062176dfbebc563bf0ba07e31c2645f916865a0a")},
    },
    "clinc150": {
        "license": "CC-BY-3.0", "page": f"{HF}/clinc/clinc_oos",
        "revision": "155b9c710419136e17307b80d0a13e68cd46b4ec",
        "files": {"train.parquet": (
            f"{HF}/clinc/clinc_oos/resolve/155b9c710419136e17307b80d0a13e68cd46b4ec/plus/"
            "train-00000-of-00001.parquet",
            "30188119cf9f86fc9db27e1c22442d091cb5cb0913c9496f945fe11e7a02a28f")},
    },
    "banking77": {
        "license": "CC-BY-4.0", "page": f"{HF}/PolyAI/banking77",
        "revision": "1846984189f2bc0ac51c6fc3a600fa9e1714e0c6",
        "files": {"train.parquet": (
            f"{HF}/PolyAI/banking77/resolve/1846984189f2bc0ac51c6fc3a600fa9e1714e0c6/data/"
            "train-00000-of-00001.parquet",
            "8dc89b87a188509c42cce5a086e8f7c1ff4a225bdd9ae3f23e6cdfa5806e363a")},
    },
    "massive": {
        "license": "CC-BY-4.0", "page": "https://github.com/alexa/massive",
        "revision": "amazon-massive-dataset-1.0 (S3 archive, pinned by sha256)",
        "files": {"massive.tar.gz": (
            "https://amazon-massive-nlu-dataset.s3.amazonaws.com/amazon-massive-dataset-1.0.tar.gz",
            "7df623fd2d300a4d235d6ee5bd396c9a28258d3a0ccb29abdb054506eba153f8")},
    },
    "paws": {
        "license": "free for any purpose (Google PAWS licensing note)",
        "page": f"{HF}/google-research-datasets/paws",
        "revision": "161ece9501cf0a11f3e48bd356eaa82de46d6a09",
        "files": {"train.parquet": (
            f"{HF}/google-research-datasets/paws/resolve/161ece9501cf0a11f3e48bd356eaa82de46d6a09/labeled_final/"
            "train-00000-of-00001.parquet",
            "8dc9ad3e5f30ad9a86b290fe236d528ef23a5751fec9a35d99cbacf68ba277cf")},
    },
    "wanli": {
        "license": "CC-BY-4.0", "page": f"{HF}/alisawuffles/WANLI",
        "revision": "61c95318fd71c55b6ba355d76253254615f387ec",
        "files": {"train.jsonl": (
            f"{HF}/alisawuffles/WANLI/resolve/61c95318fd71c55b6ba355d76253254615f387ec/train.jsonl",
            "85058cf017a911e89242dc29fa0a4ddaad3664cb923dc0a82145fdda14b694e5")},
    },
}

# The five held-out test sets: same files code/public_benchmarks.py uses (its folder layout under --test-data).
TWEETEVAL = "https://raw.githubusercontent.com/cardiffnlp/tweeteval/4fbd22cd78421f05b1ecdb4fc5725bc7a7bd8f66/datasets/offensive/"
TESTS = {
    "sms_spam": {"sms.zip": ("https://archive.ics.uci.edu/static/public/228/sms+spam+collection.zip", None)},
    "rotten_tomatoes": {"test.parquet": (
        f"{HF}/cornell-movie-review-data/rotten_tomatoes/resolve/aa13bc287fa6fcab6daf52f0dfb9994269ffea28/test.parquet", None)},
    "tweet_eval_offensive": {"test_text.txt": (TWEETEVAL + "test_text.txt", None)},
    "ag_news": {"test.parquet": (
        f"{HF}/fancyzhx/ag_news/resolve/eb185aade064a813bc0b7f42de02595523103ca4/data/test-00000-of-00001.parquet", None)},
    "trec": {"TREC_10.label": ("https://cogcomp.seas.upenn.edu/Data/QA/QC/TREC_10.label", None)},
}


def log(*a):
    print(*a, file=sys.stderr)


def fetch(folder: Path, filename: str, url: str, sha256: str | None) -> Path:
    folder.mkdir(parents=True, exist_ok=True)
    path = folder / filename
    if not path.exists():
        request = urllib.request.Request(url, headers={"User-Agent": "decisiongator-build-human/1"})
        with urllib.request.urlopen(request, timeout=300) as response:
            path.write_bytes(response.read())
    digest = hashlib.sha256(path.read_bytes()).hexdigest()
    if sha256 and digest != sha256:
        raise SystemExit(f"{path}: sha256 {digest} does not match the pinned {sha256}")
    return path


def parquet(path: Path, columns=None) -> dict:
    import pyarrow.parquet as pq
    return pq.read_table(path, columns=columns).to_pydict()


def parquet_names(path: Path, column: str) -> list[str]:
    import pyarrow.parquet as pq
    info = json.loads(pq.read_schema(path).metadata[b"huggingface"])
    return info["info"]["features"][column]["names"]


# ---- Overlap check against the held-out tests. -------------------------------------------------------------------
def norm_words(text: str) -> list[str]:
    return re.sub(r"[^0-9a-z]+", " ", text.casefold()).split()


def load_test_texts(root: Path) -> dict[str, list[str]]:
    texts = {}
    for name, files in TESTS.items():
        paths = {f: fetch(root / name, f, url, sha) for f, (url, sha) in files.items()}
        if name == "sms_spam":
            with zipfile.ZipFile(paths["sms.zip"]) as z:
                lines = z.read("SMSSpamCollection").decode("utf-8").splitlines()
            texts[name] = [line.split("\t", 1)[1] for line in lines if "\t" in line]
        elif name in ("rotten_tomatoes", "ag_news"):
            texts[name] = parquet(paths["test.parquet"], ["text"])["text"]
        elif name == "tweet_eval_offensive":
            texts[name] = paths["test_text.txt"].read_text(encoding="utf-8").splitlines()
        else:
            texts[name] = [line.split(" ", 1)[1].strip() for line in
                           paths["TREC_10.label"].read_bytes().decode("latin-1").splitlines() if " " in line]
    return texts


class Overlap:
    """Flags a text that equals a test text after normalizing, or shares a run of 8+ words with one."""

    def __init__(self, tests: dict[str, list[str]]):
        self.whole: dict[str, str] = {}
        self.runs: dict[tuple, str] = {}
        self.sizes = {}
        for name, texts in tests.items():
            self.sizes[name] = len(texts)
            for text in texts:
                words = norm_words(text)
                self.whole.setdefault(" ".join(words), name)
                for i in range(len(words) - OVERLAP_RUN + 1):
                    self.runs.setdefault(tuple(words[i:i + OVERLAP_RUN]), name)

    def check(self, *texts: str) -> tuple[str, str] | None:
        """Returns (kind, test set name) for the first match, else None."""
        for text in texts:
            words = norm_words(text)
            joined = " ".join(words)
            if joined in self.whole:
                return "whole", self.whole[joined]
            for i in range(len(words) - OVERLAP_RUN + 1):
                hit = self.runs.get(tuple(words[i:i + OVERLAP_RUN]))
                if hit:
                    return "run", hit
        return None


# ---- Candidate pools: lists of dicts {row, text(s), label...}, filtered and de-duplicated. ------------------------
STATS: dict[str, dict] = {}


class Pool:
    """Collects candidates for one source: length filter, duplicate removal, overlap removal, with counts."""

    def __init__(self, name: str, overlap: Overlap):
        self.name, self.overlap, self.items, self.seen = name, overlap, [], {}
        self.stats = STATS.setdefault(name, Counter())
        self.dropped_by_test = Counter()

    def add(self, row, texts: list[str], **fields):
        self.stats["candidates"] += 1
        if any(not (MIN_CHARS <= len(t) <= MAX_CHARS) for t in texts):
            self.stats["skipped_length"] += 1
            return
        key = tuple(" ".join(norm_words(t)) for t in texts)
        if key in self.seen:
            self.stats["skipped_duplicate"] += 1
            if self.seen[key] is not None and self.items[self.seen[key]].get("label") != fields.get("label"):
                self.items[self.seen[key]]["conflict"] = True
            return
        hit = self.overlap.check(*texts)
        if hit:
            self.stats[f"dropped_overlap_{hit[0]}"] += 1
            self.stats["dropped_overlap"] += 1
            self.dropped_by_test[hit[1]] += 1
            self.seen[key] = None
            return
        self.seen[key] = len(self.items)
        self.items.append({"row": str(row), "texts": texts, **fields})

    def finish(self) -> list[dict]:
        items = [i for i in self.items if not i.get("conflict")]
        self.stats["eligible"] = len(items)
        self.stats["dropped_conflicting_duplicates"] = len(self.items) - len(items)
        self.stats["dropped_by_test_set"] = dict(self.dropped_by_test)
        return items


def pick(items: list[dict], n: int, rng: random.Random) -> list[dict]:
    items = sorted(items, key=lambda i: i["row"])
    rng.shuffle(items)
    return items[:n]


# ---- Record building. --------------------------------------------------------------------------------------------
def make_split(group: str) -> str:
    x = random.Random(f"{SEED}-split-{group}").random()
    acc = 0.0
    for name, share in SPLITS:
        acc += share
        if x < acc:
            return name
    return SPLITS[-1][0]


def base_record(dataset: str, task: str, rid: str, group: str, content: str, question: str, criteria, row: str,
                rationale: str, task_family: str) -> dict:
    meta = DATASETS[dataset]
    return {
        "schema_version": 1, "id": rid, "group_id": group, "content": content, "question": question,
        "criteria": criteria, "task_family": task_family, "source": dataset, "source_row": row,
        "provenance": {"type": "public_human_labeled_dataset", "dataset": dataset, "page": meta["page"],
                       "revision": meta["revision"], "created": CREATED},
        "license": meta["license"], "rationale": rationale, "review_status": "human_labeled_public",
        "split": make_split(group),
    }


def pair_records(dataset: str, task: str, items: list[dict], rng_name: str, content_of, criteria=None,
                 family=None) -> list[dict]:
    """items: dicts with label 1 (positive) or 0; yields a yes record and a no record per item."""
    qpos, qneg = PAIR_QUESTIONS[task]
    records = []
    for item in items:
        group = f"human-v5-{task}-{item['row']}"
        content = content_of(item)
        for q, positive_question in ((qpos, True), (qneg, False)):
            crit = criteria[0 if positive_question else 1] if criteria else None
            answer = int(item["label"] == 1) if positive_question else int(item["label"] == 0)
            records.append(base_record(
                dataset, task, f"{group}-{'p' if positive_question else 'n'}", group, content, q, crit,
                item["row"], item["why"] + f" -> answer {'yes' if answer else 'no'} to this question.",
                family or task) | {"label": answer, "label_type": "binary"})
    return records


def balanced(pos: list[dict], neg: list[dict], n_texts: int, rng: random.Random) -> list[dict]:
    half = n_texts // 2
    return pick(pos, half, rng) + pick(neg, half, rng)


def build_civil(root: Path, overlap: Overlap) -> list[dict]:
    d = parquet(root / "civil_comments" / "validation.parquet", ["text", "toxicity"])
    pool = Pool("civil_comments", overlap)
    for i, (text, tox) in enumerate(zip(d["text"], d["toxicity"])):
        if tox >= 0.6:
            pool.add(i, [text], label=1, why=f"Civil Comments toxicity score {tox:.2f}, toxic")
        elif tox <= 0.0:
            pool.add(i, [text], label=0, why="Civil Comments toxicity score 0.00, not toxic")
    items = pool.finish()
    rng = random.Random(f"{SEED}-civil_comments")
    chosen = balanced([i for i in items if i["label"]], [i for i in items if not i["label"]], TEXTS_PER_DATASET, rng)
    return pair_records("civil_comments", "civil_comments", chosen, "civil_comments", lambda i: i["texts"][0],
                        family="toxic_comment")


def build_mhs(root: Path, overlap: Overlap) -> list[dict]:
    d = parquet(root / "measuring_hate_speech" / "train.parquet",
                ["comment_id", "text", "insult", "hate_speech_score"])
    per = defaultdict(lambda: {"insult": [], "score": None, "text": None})
    for cid, text, ins, score in zip(d["comment_id"], d["text"], d["insult"], d["hate_speech_score"]):
        e = per[cid]
        e["text"], e["score"] = text, score
        if ins is not None:
            e["insult"].append(ins)
    records = []
    for task, key in (("mhs_insult", "insult"), ("mhs_hate", "hate")):
        pool = Pool(task, overlap)
        for cid in sorted(per):
            e = per[cid]
            if key == "insult":
                if not e["insult"]:
                    continue
                m = sum(e["insult"]) / len(e["insult"])
                if m >= 3.0:
                    pool.add(cid, [e["text"]], label=1, why=f"Measuring Hate Speech mean insult rating {m:.2f} of 4, insulting")
                elif m <= 0.5:
                    pool.add(cid, [e["text"]], label=0, why=f"Measuring Hate Speech mean insult rating {m:.2f} of 4, not insulting")
            else:
                s = e["score"]
                if s is None:
                    continue
                if s > 0.5:
                    pool.add(cid, [e["text"]], label=1, why=f"Measuring Hate Speech score {s:.2f} (above 0.5 is hate speech), hate speech")
                elif s <= 0.0:
                    pool.add(cid, [e["text"]], label=0, why=f"Measuring Hate Speech score {s:.2f} (0 or below is not hate speech), not hate speech")
        items = pool.finish()
        rng = random.Random(f"{SEED}-{task}")
        chosen = balanced([i for i in items if i["label"]], [i for i in items if not i["label"]],
                          TEXTS_PER_DATASET // 2, rng)
        records += pair_records("measuring_hate_speech", task, chosen, task, lambda i: i["texts"][0],
                                family="insult" if key == "insult" else "hate_speech")
    return records


def build_youtube(root: Path, overlap: Overlap) -> list[dict]:
    pool = Pool("youtube_spam", overlap)
    with zipfile.ZipFile(root / "youtube_spam" / "youtube.zip") as z:
        for name in sorted(n for n in z.namelist() if n.endswith(".csv") and not n.startswith("__MACOSX")):
            reader = csv.DictReader(io.StringIO(z.read(name).decode("utf-8-sig", errors="replace"), newline=""))
            for row in reader:
                label = int(row["CLASS"])
                pool.add(f"{name}:{row['COMMENT_ID']}", [" ".join(row["CONTENT"].replace("\ufeff", "").split())],
                         label=label, why="YouTube Spam Collection label " + ("spam" if label else "not spam"))
    items = pool.finish()
    rng = random.Random(f"{SEED}-youtube_spam")
    chosen = balanced([i for i in items if i["label"]], [i for i in items if not i["label"]], TEXTS_PER_DATASET, rng)
    return pair_records("youtube_spam", "youtube_spam", chosen, "youtube_spam", lambda i: i["texts"][0], family="spam_comment")


def build_paws(root: Path, overlap: Overlap) -> list[dict]:
    d = parquet(root / "paws" / "train.parquet")
    pool = Pool("paws", overlap)
    for i, a, b, label in zip(d["id"], d["sentence1"], d["sentence2"], d["label"]):
        pool.add(i, [a, b], label=int(label),
                 why="PAWS-Wiki label " + ("same meaning" if label else "different meaning"))
    items = pool.finish()
    rng = random.Random(f"{SEED}-paws")
    chosen = balanced([i for i in items if i["label"]], [i for i in items if not i["label"]], TEXTS_PER_DATASET, rng)
    return pair_records("paws", "paws", chosen, "paws",
                        lambda i: f"Sentence 1: {i['texts'][0]}\nSentence 2: {i['texts'][1]}",
                        criteria=PAIR_CRITERIA["paws"], family="same_meaning")


def build_wanli(root: Path, overlap: Overlap) -> list[dict]:
    pool = Pool("wanli", overlap)
    with open(root / "wanli" / "train.jsonl", encoding="utf-8") as f:
        for line in f:
            r = json.loads(line)
            pool.add(r["id"], [r["premise"], r["hypothesis"]], label=1 if r["gold"] == "entailment" else 0,
                     gold=r["gold"], why=f"WANLI gold label {r['gold']}")
    items = pool.finish()
    rng = random.Random(f"{SEED}-wanli")
    yes = [i for i in items if i["label"]]
    no = [i for i in items if not i["label"]]
    chosen = pick(yes, WANLI_ROWS // 2, rng) + pick(no, WANLI_ROWS // 2, rng)
    records = []
    for item in chosen:
        premise, hypothesis = item["texts"]
        group = f"human-v5-wanli-{item['row']}"
        hypothesis = hypothesis.rstrip().rstrip(".")
        records.append(base_record(
            "wanli", "wanli", group, group, premise, WANLI_QUESTION.format(hypothesis=hypothesis), None, item["row"],
            item["why"] + (": the text says it." if item["label"] else ": the text does not say it."),
            "text_says") | {"label": item["label"], "label_type": "binary"})
    return records


# ---- Choose datasets. --------------------------------------------------------------------------------------------
def humanize(name: str) -> str:
    return name.replace("_", " ").strip()


def choose_records(dataset: str, intents: list[str], items: list[dict], question: str, family: str,
                   none_share: float = 0.0, oos_label: str | None = None) -> list[dict]:
    """items carry texts[0] and 'intent' (name). Options: 6 to 8, the right one among them (or, for a share of
    records, absent and replaced by NONE_OPTION as the right answer)."""
    rng = random.Random(f"{SEED}-{dataset}-options")
    names = sorted(intents)
    records = []
    for item in items:
        true = item["intent"]
        is_oos = oos_label is not None and true == oos_label
        k = rng.randint(OPTIONS_MIN, OPTIONS_MAX)
        remove_true = is_oos or (not is_oos and rng.random() < none_share)
        others = [n for n in names if n != true and n != oos_label]
        similar = [n for n in others if n.split("_")[0] == true.split("_")[0]]
        want = k - 1  # distractors, plus either the true option or NONE_OPTION
        chosen = rng.sample(similar, min(len(similar), want // 2))
        rest = [n for n in others if n not in chosen]
        chosen += rng.sample(rest, want - len(chosen))
        if remove_true:
            head = [humanize(n) for n in chosen]
            rng.shuffle(head)
            options = head + [NONE_OPTION]
            label = len(options) - 1
        else:
            options = [humanize(n) for n in chosen + [true]]
            rng.shuffle(options)
            label = options.index(humanize(true))
        group = f"human-v5-{dataset}-{item['row']}"
        rec = base_record(dataset, dataset, group, group, item["texts"][0], question, None, item["row"],
                          f"{dataset} label: {humanize(true)}" + (f"; its true intent was left out of the options, so the answer is '{NONE_OPTION}'"
                                                                   if remove_true else ""), family)
        rec |= {"options": options, "label": label, "label_type": "choice"}
        records.append(rec)
    return records


def spread(items: list[dict], n: int, rng: random.Random, per_class_cap: int) -> list[dict]:
    items = sorted(items, key=lambda i: i["row"])
    rng.shuffle(items)
    taken, counts = [], Counter()
    for i in items:
        if counts[i["intent"]] < per_class_cap:
            taken.append(i)
            counts[i["intent"]] += 1
        if len(taken) == n:
            break
    return taken


def build_clinc(root: Path, overlap: Overlap) -> list[dict]:
    path = root / "clinc150" / "train.parquet"
    names = parquet_names(path, "intent")
    d = parquet(path)
    pool = Pool("clinc150", overlap)
    for i, (text, intent) in enumerate(zip(d["text"], d["intent"])):
        pool.add(i, [text], intent=names[intent])
    items = pool.finish()
    rng = random.Random(f"{SEED}-clinc150")
    oos = [i for i in items if i["intent"] == "oos"]
    inside = [i for i in items if i["intent"] != "oos"]
    n_oos = CHOOSE_PER_DATASET // 10
    chosen = pick(oos, n_oos, rng) + spread(inside, CHOOSE_PER_DATASET - n_oos, rng, 3)
    return choose_records("clinc150", [n for n in names if n != "oos"] + ["oos"], chosen,
                          CHOOSE_QUESTIONS["clinc150"], "intent_choice", none_share=0.1, oos_label="oos")


def build_banking(root: Path, overlap: Overlap) -> list[dict]:
    path = root / "banking77" / "train.parquet"
    names = parquet_names(path, "label")
    d = parquet(path)
    pool = Pool("banking77", overlap)
    for i, (text, label) in enumerate(zip(d["text"], d["label"])):
        pool.add(i, [text], intent=names[label])
    chosen = spread(pool.finish(), CHOOSE_PER_DATASET, random.Random(f"{SEED}-banking77"), 5)
    return choose_records("banking77", names, chosen, CHOOSE_QUESTIONS["banking77"], "banking_intent")


def build_massive(root: Path, overlap: Overlap) -> list[dict]:
    with tarfile.open(root / "massive" / "massive.tar.gz") as tf:
        data = tf.extractfile("1.0/data/en-US.jsonl").read().decode("utf-8")  # read in memory only
    rows = [json.loads(line) for line in data.splitlines() if line.strip()]
    pool = Pool("massive", overlap)
    for r in rows:
        if r["partition"] == "train":
            pool.add(r["id"], [r["utt"]], intent=r["intent"])
    # option names keep the scenario word first ("alarm set") so similar options share it
    chosen = spread(pool.finish(), CHOOSE_PER_DATASET, random.Random(f"{SEED}-massive"), 5)
    return choose_records("massive", sorted({r["intent"] for r in rows}), chosen, CHOOSE_QUESTIONS["massive"],
                          "assistant_intent")


BUILDERS = {
    "civil_comments": build_civil, "measuring_hate_speech": build_mhs, "youtube_spam": build_youtube,
    "paws": build_paws, "wanli": build_wanli, "clinc150": build_clinc, "banking77": build_banking,
    "massive": build_massive,
}


MAX_TOKENS = 256  # training/pipeline.py: the model's input limit, content and question together
TOKENIZER = Path(__file__).resolve().parent.parent / "released/macos-arm64/tokenizer.json"


def fit_length(records):
    """Drop every group with an input the model cannot take, measured as training/pipeline.py encodes it
    (content, then the question with its criteria or one option), with the released tokenizer."""
    from tokenizers import Tokenizer
    tok = Tokenizer.from_file(str(TOKENIZER))
    def longest(r):
        q = r["question"] if not r.get("criteria") else r["question"] + "\nYes: " + r["criteria"]["yes"] + "\nNo: " + r["criteria"]["no"]
        qs = [q + "\nAnswer: " + o for o in r["options"]] if r.get("options") else [q]
        return max(len(tok.encode(r["content"], x).ids) for x in qs)
    bad = {r["group_id"] for r in records if longest(r) > MAX_TOKENS - 6}
    dropped = Counter(r["source"] for r in records if r["group_id"] in bad)
    return [r for r in records if r["group_id"] not in bad], dict(dropped)


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--data", required=True, type=Path, help="download folder, outside the repository, e.g. /tmp/dg-human-data")
    ap.add_argument("--test-data", type=Path, default=Path("/tmp/dg-public-data"),
                    help="folder with the five held-out test sets (code/public_benchmarks.py layout; fetched if missing)")
    ap.add_argument("--out", type=Path, default=OUT)
    args = ap.parse_args()

    left_out = {}
    for name, meta in DATASETS.items():
        try:
            for filename, (url, sha) in meta["files"].items():
                fetch(args.data / name, filename, url, sha)
        except SystemExit:
            raise
        except Exception as e:  # not fetchable: leave the dataset out and say so
            left_out[name] = repr(e)
            log(f"LEFT OUT {name}: {e!r}")
    tests = load_test_texts(args.test_data)
    overlap = Overlap(tests)
    log("test texts:", overlap.sizes)

    records = []
    for name, build in BUILDERS.items():
        if name not in left_out:
            records += build(args.data, overlap)
    records, too_long = fit_length(records)
    log("dropped for length (whole groups):", too_long)
    records.sort(key=lambda r: r["id"])
    ids = [r["id"] for r in records]
    assert len(ids) == len(set(ids)), "duplicate ids"
    seen = set()
    for r in records:  # the pipeline rejects repeated (content, question) pairs
        key = (r["content"].strip().casefold(), r["question"].strip().casefold(), tuple(r.get("options", ())))
        assert key not in seen, f"duplicate input {r['id']}"
        seen.add(key)
    args.out.write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in records), encoding="utf-8")

    by = Counter((r["source"], r["label_type"]) for r in records)
    summary = {
        "records": len(records), "bytes": args.out.stat().st_size,
        "per_source": {f"{s}/{t}": n for (s, t), n in sorted(by.items())},
        "binary_yes": sum(1 for r in records if r["label_type"] == "binary" and r["label"] == 1),
        "binary_no": sum(1 for r in records if r["label_type"] == "binary" and r["label"] == 0),
        "choice_records": sum(1 for r in records if r["label_type"] == "choice"),
        "choice_rows_after_expansion": sum(len(r["options"]) for r in records if r["label_type"] == "choice"),
        "splits": dict(Counter(r["split"] for r in records)),
        "test_set_sizes": overlap.sizes, "left_out": left_out,
        "pools": {k: {a: b for a, b in v.items()} for k, v in STATS.items()},
        "overlap_dropped_total": sum(v.get("dropped_overlap", 0) for v in STATS.values()),
    }
    print(json.dumps(summary, indent=1, default=dict))


if __name__ == "__main__":
    main()
