# human-v16: human-v7 without the Measuring Hate Speech records

`human-v16.jsonl` is [`human-v7.jsonl`](human-v7.md) with the 2,000 Measuring Hate Speech records removed: 6,899 records, the other six datasets unchanged, byte for byte and in the same order.

Why: those comments come from Twitter, Reddit and YouTube, and we could not show that training a released model on them is allowed ([what the terms say](../specs/open-training.md#measuring-hate-speech-left-out-2026-12-28)).

Rebuild from `human-v7.jsonl` (gives an identical file, sha256 `41b48b39...000996`):

    uv run --no-project --script data/make_human_v16.py

`retrain.py --check-only` with human-v15's other files passed on 2026-12-28: 2,630 human records (3,675 training rows) beside 3,674 synthetic rows. The freed places go to the other datasets, so there are more Civil Comments (614 training records, 490 before). Trained on 2026-12-29 and released as version 0.5.0 ([results](../reports/retrain-human-v5.md)).

Licenses, credits, labels, questions and the overlap check are those of [human-v5.md](human-v5.md), minus the YouTube Spam Collection and Measuring Hate Speech.
