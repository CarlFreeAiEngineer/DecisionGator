# Can a small offline model make your program's decisions? We sat the exam

*It got every easy question right, 72% of the medium ones, and could not even finish reading most of the hard ones. Carl Free, 2026-12-24.*

Your program needs a yes or a no. "Is this person asking for a refund?" The big hosted models will answer it beautifully, for a fee, once you have sent them your customer's words. The small ones that run on your own machine all say they are nearly as good. Somebody is not telling you something.

There is an exam for this. JevBench is an independent, open benchmark for decision models: models that answer a fixed question with a probability instead of writing prose. 231 of its questions are public. So we sat our own model down in front of all of them, one time, with the rules fixed beforehand, and wrote down whatever happened.

## The result

DecisionGator is a 435-million-parameter model inside an ordinary library file. It runs on a normal processor with no network.

| Part of the exam | Questions | Right | By guessing |
| --- | ---: | ---: | ---: |
| Easy: one short message, one clear answer | 48 | **48 (100%)** | 28% |
| Medium: rules, routing, "is this answer good enough?" | 72 | **52 (72%)** | 31% |
| Hard: long policies, several steps, traps | 111 | **16 (14%)** | 34% |

That last line is worse than guessing, and here is why: **82 of the 111 hard questions are too long for it.** It reads 256 tokens at a time, about 200 words, and some of those questions run past 2,000 words. It does not guess at what it could not read. It returns an error, and we counted every error as wrong. Of the 29 hard questions that did fit, it got 16.

## How the big ones did

On the same 72 medium questions, JevBench published these scores in September 2026:

| Model | Right, of 72 | Where it runs |
| --- | ---: | --- |
| Jev 1.13.0 (TypeSafe AI) | 98.6% | their servers |
| GPT-5.6 Luna, low effort | 97.2% | their servers |
| **DecisionGator 0.4.1** (our own run) | **72.2%** | your program, no network |
| open-jev-deberta-v3-large | 43.1% | your computer |
| Always giving the most common answer | 16.7% | nowhere |

If your questions look like the medium set and you may send the text away, use one of the big ones. Really.

## The number that surprised us

A wrong answer is annoying. A wrong answer said with confidence is what costs you money. So we looked at the 73 questions where DecisionGator was at least 90% sure of itself.

**It was right on 72 of them.**

It knew what it knew. On the easy and medium questions together, it was that sure on 70 of 120 and right on all 70. The other 50 it got right 30 times, and it had told us, with a low number, that they were the shaky ones.

That is a plan, not just a score:

1. Ask the small model first. It costs nothing and the words stay on your machine.
2. If it is 90% sure, act.
3. If it is not, send that one to a person, or to the expensive model.

In this exam that would have settled 58% of the easy and medium questions on the spot, without a mistake. 70 questions is a small sample, though, and our [tests on real tweets](https://github.com/CarlFreeAiEngineer/DecisionGator/blob/main/reports/public-benchmarks-v4.1.md) let more wrong answers through that gate, so check it on 100 examples of your own.

## Where it falls down

- **Long text.** Anything past about 200 words has to be cut into pieces first.
- **"Which specialist should take this?"** 5 of 12 on the medium set. It kept choosing "coding agent" for things that were not code.
- **"Is this answer good enough?"** 7 of 12, hardly better than a coin.
- **Speed with many options.** It reads the text once per option. On a 6-core server, a yes/no took about 0.9 seconds and a five-way choice about 2.5. An Apple M1 Pro laptop needs 0.1 to 0.3 seconds for a yes/no ([measured](https://github.com/CarlFreeAiEngineer/DecisionGator/blob/main/reports/accuracy-v4.1.md)).

## Where it is good

Short messages with a plain question: what the customer wants (21 of 24), pulling out a stated fact (21 of 24), checking a fact against a text (12 of 12), rating on a described scale (12 of 12), and choosing the right tool for a request (12 of 12).

## Try to break it

```python
from decisiongator import is_yes_p

p = is_yes_p("Any chance I could come in next Tuesday?", "Is this person asking for an appointment?")
if p >= 0.9:   book()
elif p <= 0.1: ignore()
else:          ask_a_person()
```

[Run it in your browser](https://DecisionGator.com/try.html) with a sentence of your own. Nothing you type leaves the page.

I make DecisionGator (free, Apache-2.0), so do not take my word for the table: [the script, every answer and the exact version of the exam](https://github.com/CarlFreeAiEngineer/DecisionGator/blob/main/reports/jevbench-public.md) are public. JevBench also keeps hidden questions that only its maintainers can score. They have now done it (below).

## Then the examiners ran it themselves (2026-12-30)

JevBench measured our newer version, 0.5.0, on 1,500 questions, 1,200 of them hidden. [Their result](https://benchmarkheaven.com/jev-models/decisiongator-0.5.0) is low, and here it is:

- **It could read 826 of the 1,500.** Version 0.5.0 takes 512 tokens, twice what 0.4.1 took. The other 674 questions are longer than that, and each counts as wrong.
- **Intelligence: 18.3 of 100.** That is their score for right answers after taking away what guessing would get. Their questions are in 23 languages; DecisionGator is made for English only.
- **Calibration: 77.8 of 100.** That is how well its "90% sure" matches how often it is right.
- **Speed 69.8, cost 83.6.** Half the answers took 0.75 seconds or less on their processor, with no graphics card.

So: for long documents or other languages, choose something else. For a short English message and a plain question, the tables above are the better guide, and 100 examples of your own are better still.
