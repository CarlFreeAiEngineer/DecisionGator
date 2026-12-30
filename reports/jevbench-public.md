# JevBench, the 231 public questions

Run 2026-12-24 with the released 0.4.1 Linux wheel and `code/jevbench_public.py`, once, on JevBench commit `609a664e81f4` (`datasets/public`; `original.jsonl` has the SHA-256 `5c2414ed...` that JevBench's own September results name). Every answer: [jevbench-public.json](jevbench-public.json). The page for readers: [website/exam.md](../website/exam.md).

How each kind of question becomes a call was fixed before scoring and is written at the top of the script; nothing was tuned on these questions, and none is in 0.4.1's training data. A question over the 256-token limit gets an error and counts as wrong.

| Part | Questions | Fit the limit | Right, of all | Right, of those that fit | By guessing | Right when 90% sure | Median time |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| easy | 48 | 48 | 48 (100.0%) | 100.0% | 28.4% | 44 of 44 | 2.1 s |
| original | 72 | 72 | 52 (72.2%) | 72.2% | 31.1% | 26 of 26 | 2.4 s |
| hard | 111 | 29 | 16 (14.4%) | 55.2% | 33.6% | 2 of 3 | 8.9 s |
| all | 231 | 149 | 116 (50.2%) | 77.9% | 31.8% | 72 of 73 | 2.4 s |

**By family, easy and original together:** fact 12 of 12, ordinal 12 of 12, tool selection 12 of 12, intent 21 of 24, extraction 21 of 24, policy 10 of 12, adequacy 7 of 12, routing 5 of 12.

**Others on the same 72 `original` questions** (JevBench's `RESULTS.md`, September 2026, not run by us): Jev 1.13.0 98.6%, GPT-5.6 Luna low effort 97.2%, open-jev-deberta-v3-large 43.1%, always the commonest label 16.7%. JevBench's floor is one fixed label; "by guessing" above is the average of 1 over the number of options.

**What it says about the product.**

- The 256-token limit is the biggest single weakness: 82 of 111 hard questions could not be read at all. Raising the limit alone does not help: [longer-input.md](longer-input.md).
- Confidence is worth more than accuracy here: 73 answers at 0.9 or more, 1 wrong (`hard-sol-a-trap-08`, on time against late, 0.93).
- Routing among described specialists is weak: 6 of the 7 misses chose `coding_agent`.

**Speed** is from the agent's 6-core virtual machine while it did other work: median 0.9 seconds for a yes/no on the easy and original parts, 2.5 for five options.

## JevBench's own run of 0.5.0 (2026-12-30)

Asked for on 2026-12-24 ([issue 260](https://github.com/fstandhartinger/jevbench/issues/260)), done by its maintainer, not by us: [result](https://benchmarkheaven.com/jev-models/decisiongator-0.5.0), release v1.8.181. Not comparable with the table above: another version, and 1,500 questions (1,200 hidden, 300 public) in 23 languages.

| Measure | 0.5.0 |
| --- | ---: |
| Questions that fit 512 tokens | 826 of 1,500 (the other 674 count as wrong) |
| Intelligence (right answers, corrected for guessing) | 18.3 |
| Calibration | 77.8 |
| Speed | 69.8 |
| Cost (their estimate) | 83.6 |
| Capability (mean of the first two scores) | 48.1, not ranked |
| Composite | 5.7, place 500 |
| Median time, on their CPU | 0.752 s (95 in 100 under 6.8 s) |

- They used the mapping in `code/jevbench_public.py` and the released `model.onnx`. Nothing was cut to fit.
- 20 answers took over 10 seconds and count as wrong by their rule.
- Capability is ranked only up to a median of 1.23 seconds; they count ours as 1.65 (twice the measured time plus 0.15), which is probably why it has no rank.
- They do not publish how many of the 826 were right, so how much of the low score is length and how much is language or difficulty is not known.
- For a new version, add a comment with its revision to the issue; no adapter is needed.
