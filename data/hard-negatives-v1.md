# Hard negatives v1

`hard-negatives-v1.jsonl` holds 160 groups of 2 records (320 records). A retrained model answered "yes" whenever a text had the surface signs of the thing asked about (a link, a sales phrase, the word "refund", an instruction), even when the text only mentioned, quoted, reported or complained about it, or answered a request for it. In each group both records share one question; one text (label 1) is the thing really happening, the other (label 0) only mentions it, with similar words. Field layout is the same as `data/policy-pairs-v1.jsonl`; `source` is `decisiongator-hard-negatives-v1`, `review_status` is `synthetic_unreviewed`. Which record of a pair is the yes is mixed (80 of the `-1` records are yes, 80 are no).

## Kinds (mixed, not tagged in the records)

- Quoted or forwarded messages pasted as evidence, training examples, scam samples.
- Reports and complaints about the thing ("these ads keep appearing, please remove them").
- Links or contact details the reader explicitly asked for, given by an official account or a helper.
- Warnings and education about the thing.
- Hypotheticals, negations and plans that did not happen ("I am not asking for a refund").

## Counts

Splits are by whole group: groups 1-134 `train` (268 records), 135-150 `validation` (32), 151-160 `calibration` (20). Groups were shuffled across the 16 families, 10 groups per family (train covers 16 families, validation 11, calibration 7). Criteria are set on 108 of 320 records (about one third), identical on both records of a group.

| Family | Groups | Train | Validation | Calibration |
| --- | --- | --- | --- | --- |
| appointment_intent | 10 | 7 | 3 | 0 |
| cancellation_intent | 10 | 8 | 2 | 0 |
| refund_intent | 10 | 10 | 0 | 0 |
| urgency | 10 | 9 | 1 | 0 |
| routing | 10 | 8 | 0 | 2 |
| permissions | 10 | 8 | 1 | 1 |
| eligibility | 10 | 9 | 1 | 0 |
| numeric_criteria | 10 | 9 | 0 | 1 |
| evidence_presence | 10 | 9 | 1 | 0 |
| events_timeline | 10 | 9 | 1 | 0 |
| duplicate_reports | 10 | 7 | 2 | 1 |
| spam_promotion | 10 | 8 | 2 | 0 |
| email_screening | 10 | 7 | 0 | 3 |
| quoted_instructions | 10 | 8 | 1 | 1 |
| negation | 10 | 9 | 1 | 0 |
| everyday | 10 | 9 | 0 | 1 |

## Checks

`pipeline.read_data` loads these 320 records together with `policy-pairs-v1.jsonl` (680 records) without error. A script confirmed that every group has one question, two different contents, labels {0, 1} and identical criteria on both records; that the longest record is 47 words (limit about 180); and that no content equals any content (case-insensitive) in `data/*.jsonl` or `data/v4/*.jsonl`, held-out test files included (exact-duplicate comparison by script only). The held-out tests (`spam-comments-test`, `v4/test-*`, `evaluation-v2`, `email-address-test`) were not read by the author. Keep these groups out of any held-out test.

## Limits

Single-author synthetic examples, not independently reviewed. The two records of a group are correlated, so 320 records are 160 independent situations at most.

License: CC0-1.0.

Reviewed 2026-12-21 by the run that commissioned it: 8 groups spot-checked; 12 questions that said "the email" or "the message" while the "no" text quotes one (so the quoted message itself did the thing) were reworded to ask about the writer ("Is the writer threatening the reader?"), for both records of each group: groups 009, 036, 045, 054, 058, 079, 110, 125, 136, 137, 151, 153.
