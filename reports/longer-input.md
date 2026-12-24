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
