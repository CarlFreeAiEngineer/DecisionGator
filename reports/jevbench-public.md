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

JevBench ranks models on hidden questions too, which only its maintainers can run (asked for on 2026-12-24).
