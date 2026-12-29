#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///
"""Take the Measuring Hate Speech comments' text out of data/human-v5.jsonl, human-v6.jsonl and human-v7.jsonl.

    uv run --no-project --script data/strip_comment_text.py

Those comments were written by people on Twitter, Reddit and YouTube, and we could not show that we may pass their
words on (specs/open-training.md). `content` becomes null; ids, labels, questions and `source_row` (the
comment's number in the dataset) stay. build_human.py, make_human_v6.py and make_human_v7.py bring the text back
from the dataset itself: run this again before committing.
"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent

for name in ('human-v5.jsonl', 'human-v6.jsonl', 'human-v7.jsonl'):
    lines, emptied = [], 0
    for line in (HERE / name).read_text(encoding='utf-8').split('\n'):
        if line.strip():
            record = json.loads(line)
            if record['source'] == 'measuring_hate_speech' and record['content'] is not None:
                record['content'] = None
                line = json.dumps(record, ensure_ascii=False)
                emptied += 1
        lines.append(line)
    (HERE / name).write_text('\n'.join(lines), encoding='utf-8', newline='')
    print(f'{name}: text taken out of {emptied} records')
