#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///
"""Write data/human-v7.jsonl: data/human-v6.jsonl with a written rule (`criteria`) on about half the yes/no groups.

    uv run --no-project --script data/make_human_v7.py

Why: in the human-v6-1 run the model began ignoring `criteria` (all 4 spam-test misses), and nearly every human record
had `criteria: null`, so the mix taught it to answer from the question alone. Each rule below restates how the
dataset's own labels were drawn (build_human.py: toxicity >= 0.6 against 0.0, mean insult >= 3 of 4 against <= 0.5,
hate speech score > 0.5 against <= 0, WANLI entailment against neutral or contradiction), so no label changes.
Groups are chosen with a fixed seed; a yes/no pair keeps or loses its rule together. Choose records are copied as
they are. See human-v7.md.
"""
import json
import random
from pathlib import Path

HERE = Path(__file__).resolve().parent
SHARE = 0.5

TOXIC = ("The comment is rude, disrespectful or hostile toward someone: insults, slurs, threats, or obscenity "
         "aimed at people.")
NOT_TOXIC = "The comment may disagree, criticise or be blunt, but it is not rude or hostile toward anyone."
INSULT = "The comment calls a person or group names, mocks them, or speaks of them with contempt."
NO_INSULT = "The comment says nothing demeaning about any person or group."
HATE = ("The comment attacks or demeans people for who they are (race, religion, gender, sexuality, disability, "
        "origin) or calls for harm to them.")
NO_HATE = "The comment does not attack or demean any group of people for who they are."
SAYS = "The text states it, or it follows necessarily from what the text says."
NOT_SAYS = "The text contradicts it, or only makes it possible or likely without actually saying it."

RULES = {  # question -> criteria
    "Is this comment toxic?": {"yes": TOXIC, "no": NOT_TOXIC},
    "Is this comment civil and respectful?": {"yes": NOT_TOXIC, "no": TOXIC},
    "Does this comment insult someone?": {"yes": INSULT, "no": NO_INSULT},
    "Is this comment free of insults?": {"yes": NO_INSULT, "no": INSULT},
    "Is this comment hate speech?": {"yes": HATE, "no": NO_HATE},
    "Is this comment free of hate speech?": {"yes": NO_HATE, "no": HATE},
}

records = [json.loads(line) for line in (HERE / "human-v6.jsonl").read_text(encoding="utf-8").splitlines()
           if line.strip()]
groups = sorted({r["group_id"] for r in records if r.get("label_type") == "binary" and r.get("criteria") is None})
chosen = set(random.Random("human-v7-criteria").sample(groups, round(len(groups) * SHARE)))

added = 0
for r in records:
    if r["group_id"] not in chosen:
        continue
    if r["source"] == "wanli":
        rule = {"yes": SAYS, "no": NOT_SAYS}
    else:
        rule = RULES[r["question"]]
    r["criteria"] = dict(rule)
    r["id"] = r["id"].replace("human-v5-", "human-v7-", 1)
    added += 1

(HERE / "human-v7.jsonl").write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in records),
                                     encoding="utf-8", newline="")
with_rule = sum(r.get("criteria") is not None for r in records)
print(f"human-v7.jsonl: {len(records)} records, criteria added to {added} ({len(chosen)} of {len(groups)} groups); "
      f"{with_rule} records now carry criteria")
