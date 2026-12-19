# human-v6: human-v5 without the YouTube spam records

`human-v6.jsonl` is [`human-v5.jsonl`](human-v5.md) with the 1,996 YouTube Spam Collection records (`source: youtube_spam`) removed: 8,899 records, the other seven datasets unchanged, byte for byte and in the same order (ids keep their `human-v5-` prefix). It tests whether those records caused the synthetic spam test to drop from 93.8% to 78.1% in the human-1 and human-3 runs ([report](../reports/retrain-human-v5.md)).

Rebuild from `human-v5.jsonl` (gives an identical file, sha256 `4718d7b3...f916b4`):

    uv run --no-project --script data/make_human_v6.py

`retrain.py --check-only --no-corrections --human data/human-v6.jsonl --human-ratio 1` passed on 2026-12-19: 2,938 human records (3,674 training rows) beside 3,674 synthetic rows. With the same ratio the draw holds more of the other datasets than human-1 did, since YouTube's share is gone.

Licenses, credits, labels, questions and the overlap check are those of [human-v5.md](human-v5.md), minus the YouTube Spam Collection.
