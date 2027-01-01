# Your model says it is 90% sure. How often is it wrong?

*On movie reviews, 1 time in 40. On angry tweets, 1 time in 5. Same model, same 90%. Carl Free, 2026-12-24.*

You did the careful thing. You did not let the program act on every answer; you wrote `if p >= 0.9`. It looks like safety. Then a customer's perfectly polite message gets blocked as abuse, you open the log, and there it is: 0.94.

Where did your 0.9 come from? For most of us: nowhere. It is a round number that feels strict.

## We checked ours

DecisionGator is our small open model that answers yes/no questions about a text with a probability. We ran it on 1,500 texts that people had labeled by hand, 500 of each kind, and looked only at the yeses it was at least 90% sure of.

| Question | Yeses at 0.9 or more | Wrong | How often |
| --- | ---: | ---: | ---: |
| "Is this movie review positive?" | 204 | 5 | 2.5% |
| "Is this message spam?" | 77 | 5 | 6.5% |
| "Is this tweet offensive?" | 44 | 9 | **20.5%** |

One cutoff, three different promises. This is not only our model's problem: a probability is only as good as the likeness between your text and what the model learned from. A big language model asked for a "confidence from 0 to 1" owes you the same check.

## Then we trained a better model, and the same 0.9 moved

*Added 2027-01-01.* The table above is version 0.4.1. Version 0.5.0 came out on 2026-12-29 and is right more often on spam and on tweets. Here is what the same 0.9 lets through now:

| Question | Yeses at 0.9 or more | Wrong | How often |
| --- | ---: | ---: | ---: |
| "Is this message spam?" (500 texts) | 71 | 1 | 1.4% |
| "Is this movie review positive?" (1,066 texts) | 429 | 16 | 3.7% |
| "Is this tweet offensive?" (500 texts) | 105 | 25 | **23.8%** |

Put the three together and 42 of 605 are wrong: 7%. That average looks fine, and it hides the tweets completely. So check each kind of text on its own, and set the cutoff again whenever the model changes, even for a better one. The rest of this page was worked out with 0.4.1: the method holds, the exact cutoffs do not.

## The fix is an hour with a spreadsheet

Take real texts from your own program. Label them yes or no by hand. Then let those labels choose the cutoff: the lowest one where no more than, say, 5% of the accepted yeses are wrong.

```python
def cutoff(labeled, allowed_wrong=0.05):
    """labeled: (probability of yes, was it really a yes) for each text you labeled."""
    best, wrong = None, 0
    ranked = sorted(labeled, key=lambda x: -x[0])
    for i, (p, yes) in enumerate(ranked, 1):
        wrong += not yes
        if wrong <= allowed_wrong * i and (i == len(ranked) or ranked[i][0] < p):
            best = p
    return best   # None: no cutoff is good enough
```

How many texts? We played it out 2,000 times for each size: label some, pick the cutoff, then see what happens on the texts nobody had labeled.

| Texts | You label | Cutoff it usually picks | Wrong yeses afterwards | Real yeses it still catches |
| --- | ---: | ---: | ---: | ---: |
| Movie reviews | 50 | 0.61 | 5.6% | 84% |
| Movie reviews | 200 | 0.60 | 5.2% | 86% |
| Spam | 50 | 0.99 | 1.4% | 83% |
| Spam | 200 | 0.96 | 4.2% | 94% |
| Offensive tweets | 50 | 0.95 | 19.2% | 21% |
| Offensive tweets | 200 | 0.99 | 15.6% | 8% |

Three different stories:

- **Movie reviews: 0.9 was too strict.** The right cutoff is about 0.6. At 0.9 we were throwing away good answers: it caught 74% of the positive reviews, and could have caught 86%.
- **Spam: 0.9 was a little too loose.** Something near 0.96 keeps the promise and still catches nearly all of it. Fifty labels already get you a safe cutoff, only a stricter one than you need.
- **Offensive tweets: no cutoff saves it.** Label 50 or label 200, the promise of 5% is broken three times over. The model does not see what those people meant by "offensive", and being pickier about its confident answers does not teach it.

That third one is the reason to do this at all. An hour of labeling tells you not to ship that one, before a customer does.

## What we would do

1. **Label 100 texts** from your own program, not from a public set, and picked at random, not the interesting ones.
2. **Pick the cutoff on them,** and a second one for a confident no, the same way.
3. **Send everything in between to a person** or to a bigger model, and keep those answers. They are your next 100 labels.
4. **If no cutoff works, stop.** Ask a narrower question ("does this message insult a person?"), add training examples, or use another model.
5. **Do it again when the texts change.** A new product, a new country, a new kind of customer.

Allow for luck: with 100 labels, the unluckiest tenth of our spam and review draws ended with 5% to 9% wrong or more, not the 5% that was asked for. If a wrong yes is expensive, ask for 2% and expect more than that.

## Try it

[Run DecisionGator in your browser](https://DecisionGator.com/try.html) on a few of your own sentences and watch the probability, not just the answer. Nothing you type leaves the page. It is free and open (Apache-2.0), and I make it. The numbers above come from [one script](https://github.com/CarlFreeAiEngineer/DecisionGator/blob/main/code/pick_threshold.py) you can run in 20 seconds, on [saved answers](https://github.com/CarlFreeAiEngineer/DecisionGator/blob/main/reports/public-benchmarks-v4.1.md) you can read one by one.
