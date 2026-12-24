---
license: cc0-1.0
language: [en]
task_categories: [text-classification, zero-shot-classification]
pretty_name: "DecisionGator yes/no: where the rule changes the answer"
size_categories: [1K<n<10K]
tags: [yes-no, decision-model, system-one, synthetic, contrast-pairs, negation, hard-negatives]
configs:
- config_name: yes_no
  default: true
  data_files:
  - {split: train, path: yes_no/train.jsonl}
  - {split: validation, path: yes_no/validation.jsonl}
  - {split: calibration, path: yes_no/calibration.jsonl}
  - {split: test, path: yes_no/test.jsonl}
- config_name: rule_pairs
  data_files:
  - {split: train, path: rule_pairs/train.jsonl}
  - {split: validation, path: rule_pairs/validation.jsonl}
  - {split: calibration, path: rule_pairs/calibration.jsonl}
- config_name: hard_negatives
  data_files:
  - {split: train, path: hard_negatives/train.jsonl}
  - {split: validation, path: hard_negatives/validation.jsonl}
  - {split: calibration, path: hard_negatives/calibration.jsonl}
- config_name: choices
  data_files:
  - {split: train, path: choices/train.jsonl}
  - {split: validation, path: choices/validation.jsonl}
  - {split: calibration, path: choices/calibration.jsonl}
  - {split: test, path: choices/test.jsonl}
---

# Yes/no questions where the easy answer is wrong

The pump failed on 3 March and was fixed on 12 March. Was it repaired promptly?

A model that has only learned what "promptly" sounds like will guess. But your rule says "within 10 days", so the answer is yes. Now change the rule to "within 7 days". Same pump, same question, and the answer is no. We looked for pairs like that in our own training data and found none, which explained why our model kept ignoring the rules people gave it. So we wrote 180 of them.

This is the data we wrote ourselves for [DecisionGator](https://DecisionGator.com/?s=hf-data), a small open model that answers yes/no and pick-one questions about a text. Take it for yours.

| Part | Rows | What it teaches |
|---|---:|---|
| `yes_no` | 4,006 | 16 kinds of everyday decision: refunds, urgency, negation, deadlines, permissions, quoted orders |
| `rule_pairs` | 360 | same text, same question, two rules, opposite answers |
| `hard_negatives` | 320 | texts that only quote, report or answer a request, without making one |
| `choices` | 340 | pick one of several options |

```python
from datasets import load_dataset
pairs = load_dataset("freeideas/DecisionGator-yes-no", "rule_pairs", split="train")
```

**Columns.** `text`, `question`, `yes_means` and `no_means` (the rule, empty when there is none), `label` (1 is yes; in `choices` it is the position in `options`, from 0), `why` (one line on the reason) and `group`. Rows of one group belong together: keep them in the same split, or the test leaks.

## Before you trust it

- **AI wrote it.** Every row was written and labeled by AI assistants, and no person has reviewed them all. In a blind check, a second AI pass agreed with all 232 labels it sampled from `yes_no` and called five of them arguable; the other parts had no such check.
- **It is tidy.** Texts are short, clean English. A model that scores well here can still stumble on real mail: ours gets 90.6% on the `yes_no` test and 79.4% on [tweets labeled by people](https://github.com/CarlFreeAiEngineer/DecisionGator/blob/main/reports/public-benchmarks-v4.1.md).
- **The released model (0.4.1) did not train on `rule_pairs` or `hard_negatives`.** In our experiments since, they fixed the mistakes they were written for, but none of those models was good enough all round to release ([what happened](https://github.com/CarlFreeAiEngineer/DecisionGator/blob/main/reports/retrain-human-v5.md)).

Found a wrong label? [Tell us](https://github.com/CarlFreeAiEngineer/DecisionGator/issues). Code that builds this: [publish_hf_dataset.py](https://github.com/CarlFreeAiEngineer/DecisionGator/blob/main/code/publish_hf_dataset.py). License: CC0, no strings.
