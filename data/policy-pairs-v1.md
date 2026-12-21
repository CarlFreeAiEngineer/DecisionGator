# Policy pairs v1

`policy-pairs-v1.jsonl` holds 180 groups of 2 records (360 records). In each group the `content` and `question` are identical and only `criteria` differ, so the correct answer flips (one 1, one 0) because of the written rule alone. Earlier training data had no such groups, and the model tended to ignore a rule that moved the answer away from the everyday reading of the question. Every record has the same field layout as `data/v4/*.jsonl`, `source` is `decisiongator-policy-pairs-v1`, and `review_status` is `synthetic_unreviewed`. Which record of a pair is the yes is mixed (91 of the `-1` records are yes, 89 are no).

## Kinds (roughly equal, about 60 groups each)

- Widening: a broad rule makes something count that the everyday reading would not (for example a noncommercial request counts as spam under a broad rule); the narrow rule says no.
- Narrowing: a strict rule excludes something the everyday reading would include.
- Threshold: a number, date or time in the rule decides it ("over 30 days" against "over 60 days"). Some threshold groups sit exactly on or near the limit.

The kind is not stored in the records; the tags were used while authoring (63 narrowing, 61 widening, 57 threshold, by the author's own labelling, so treat them as approximate).

## Counts

Splits are by whole group: groups 1-150 `train` (300 records), 151-170 `validation` (40), 171-180 `calibration` (20). Families were shuffled across groups, so every split has several (train 16, validation 13, calibration 8).

| Family | Groups | Train | Validation | Calibration |
| --- | --- | --- | --- | --- |
| appointment_intent | 11 | 7 | 4 | 0 |
| cancellation_intent | 11 | 10 | 1 | 0 |
| refund_intent | 12 | 12 | 0 | 0 |
| urgency | 11 | 9 | 1 | 1 |
| routing | 11 | 9 | 1 | 1 |
| permissions | 11 | 9 | 2 | 0 |
| eligibility | 11 | 10 | 0 | 1 |
| numeric_criteria | 11 | 10 | 1 | 0 |
| evidence_presence | 11 | 10 | 1 | 0 |
| events_timeline | 11 | 8 | 2 | 1 |
| duplicate_reports | 11 | 8 | 2 | 1 |
| spam_promotion | 11 | 8 | 1 | 2 |
| email_screening | 12 | 10 | 2 | 0 |
| quoted_instructions | 12 | 11 | 1 | 0 |
| negation | 12 | 10 | 1 | 1 |
| everyday | 11 | 9 | 0 | 2 |

## Checks and no-overlap rule

`pipeline.read_data` loads all 360 records (schema, duplicates and conflicts). A separate script confirmed that each group has identical content and question, different criteria, and labels {0, 1}; that the longest record (content, question and criteria) is 69 words, well under the 180-word limit; and that no content equals any content in `data/*.jsonl` or `data/v4/*.jsonl` (compared case-insensitively). The held-out `data/spam-comments-test.jsonl` was read only to avoid overlap; no text or situation from it is reused. Keep these groups out of any held-out test.

## Limits

These are single-author synthetic examples, not independently reviewed. The two records of a group are correlated, so 360 records are 180 independent contents at most. Some rules are stated in unusual ways on purpose; the answer follows the rule, not the everyday reading.

License: CC0-1.0.
