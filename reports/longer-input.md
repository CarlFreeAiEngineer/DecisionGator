# Can version 0.4.1 simply read longer text? (2026-12-24)

**Partly. On an easy question a text of up to about 440 tokens is judged as well as a short one; on hard questions it does worse than guessing, and is sure of itself while doing it. The limit stays at 256.**

The library already accepts a limit of up to 512; the released bundle sets 256 in its `manifest.json` (`max_tokens`), because that is the longest input it was trained on and tested with. A private copy was set to 512, nothing else changed, and asked two things ([code/long_input_test.py](../code/long_input_test.py), one run each):

| Test | Asked | Right | By guessing | At 0.9 or more |
| --- | ---: | ---: | ---: | --- |
| Movie reviews, short (188 tokens on average) | 100 | 97 | 50 | 44 yeses, 0 wrong |
| Movie reviews, long (348 tokens on average) | 100 | 97 | 50 | 48 yeses, 1 wrong |
| JevBench hard questions, 257 to 512 tokens | 31 | 7 | 12.4 | 3 of 7 right |

- **Reviews:** IMDB's public test set, 50 good and 50 bad in each group, "Is this movie review positive?". Token counts are estimated from words. The base model's own authors used IMDB in their work, so it may know this kind of text already; read this as "length alone does not break it", not as a general score.
- **JevBench:** the 82 hard questions that did not fit 256 tokens. 31 fit 512; 51 are longer still. The hard questions that do fit 256 went better (16 of 29), but these long ones ask for more steps too, so length and difficulty are mixed, and 31 is few. Every answer: [longer-input-jevbench.json](longer-input-jevbench.json).
- **Time:** 4.7 seconds a long review against 2.5 for a short one, on the agent's 6-core virtual machine.

**What follows.** Raising the limit is a one-line change but would add confident wrong answers, so it waits for a model trained on some long, reasoned examples and a test of its own. Until then, split a long text and ask about each piece, which suits "does it mention X anywhere?" and does not suit "all in all, ...?".

## The same question on a short and a long piece (2026-12-25)

The tests above mixed length with difficulty. This one does not: 160 questions about real contracts, half yes and half no, each asked of a short piece (190 tokens on average with the question) and a long one (432) that holds the same proof ([data](../data/contracts-v1.md), [code](../code/contracts_test.py), [every answer](longer-input-contracts.json); 0.4.1 with the limit set to 512, one run).

| Piece | Right | Yes found | No found | Yes at 0.9 or more | Wrong among those | Seconds each |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Short | 120 of 160 (75.0%) | 54 of 80 | 66 of 80 | 28 | 3 | 2.5 |
| Long | 111 of 160 (69.4%) | 49 of 80 | 62 of 80 | 11 | 2 | 6.1 |

**Length costs a little; contracts cost more.** 16 questions were right only on the short piece and 7 only on the long one, a difference that could still be luck (p = 0.09). On the long piece the model is above all less sure: 11 confident yeses instead of 28. But even on short pieces it is right only 3 times in 4, against 90.6% on our own test, so legal wording is a weak spot by itself. Do not use 0.4.1 to read contracts unsupervised.

## After training on contracts and longer texts (2026-12-26)

The same 160 questions, asked of human-v15 ([recipe and all its scores](retrain-human-v5.md), [every answer](longer-input-contracts-v15.json)), which was never released (0.5.0, trained the same way without one data set, scores 91.2% and 90.6%: [answers](longer-input-contracts-v16.json)):

| Piece | 0.4.1 right | human-v15 right | Yes at 0.9 or more | Wrong among those |
| --- | ---: | ---: | ---: | ---: |
| Short | 120 of 160 (75.0%) | 147 of 160 (91.9%) | 59 | 2 |
| Long | 111 of 160 (69.4%) | 146 of 160 (91.2%) | 60 | 2 |

**1,264 contract examples and a 512-token limit in training fix both problems at once:** contracts are now as good as our other tests, and a long piece is as good as a short one. The test contracts were not trained on, but the kinds of question were (the same sixteen, about confidentiality agreements), so expect less on other questions about other contracts. Whether other long texts gained as much was not tested.
