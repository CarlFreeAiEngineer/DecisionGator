# human-v7: human-v6 with written rules on half the yes/no groups

`human-v7.jsonl` is [`human-v6.jsonl`](human-v6.md) with a `criteria` (a written rule for yes and for no) added to 2,000 of its 4,000 yes/no groups, chosen with a fixed seed; a yes/no pair keeps or loses its rule together. 3,002 records gained a rule, and with PAWS-Wiki's 2,000, 5,002 of the 8,899 records now carry one. Ids of changed records start `human-v7-`. Choice records are unchanged.

Why: in the human-v6-1 run all four spam-test misses were items whose `criteria` widen a word ("spam" to cover a stranger asking for private contact), and the model answered from the question alone. Nearly every human record had `criteria: null`, which likely taught it that ([report](../reports/retrain-human-v5.md)). Each rule restates how that dataset's labels were drawn in `build_human.py` (toxicity at least 0.6 against 0.0; mean insult rating at least 3 of 4 against at most 0.5; hate speech score above 0.5 against 0 or below; WANLI entailment against neutral or contradiction), so no label changes. The rules are in `make_human_v7.py`.

Rebuild from `human-v6.jsonl` (sha256 `2c87ed88...45ae9f`):

    uv run --no-project --script data/make_human_v7.py

`retrain.py --check-only --no-corrections --human data/human-v7.jsonl --human-ratio 1` passed on 2026-12-20: the same 2,938 human records as human-v6-1 (3,674 training rows) beside 3,674 synthetic rows, so a run differs from human-v6-1 only by the rules.

Licenses, credits, labels, questions and the overlap check are those of [human-v5.md](human-v5.md), minus the YouTube Spam Collection.
