# Sorting support tickets into 15 categories: do you need an LLM?

*For a day, maybe. After that, probably not. We measured where the line is. Carl Free, 2026-12-23.*

Every ticket goes to the big chat model. It reads your whole instruction sheet again, thinks, and writes back one word: "billing". On a quiet Tuesday nobody minds. Then something breaks, a thousand people write in at once, and the one part of your system that has to be fast is standing in a queue at somebody else's API.

The advice you get is always the same: "Don't use an LLM for that, train a small classifier." It is good advice with a hole in it. A classifier needs labeled tickets, and you have none. So how many do you need, and what do you do until then?

## The test

We took 150 messages written by people for a public test set, 10 from each of the 15 banking requests in CLINC150: "what's my routing number", "freeze my account for me", "this charge is bs". Two ways to sort them:

- **A small model with no training.** DecisionGator, a library that runs on an ordinary processor, was given the message, the question "What does the customer want?" and 15 plain descriptions such as "to freeze their bank account". It was not trained on this set.
- **A plain old classifier.** It counts words (TF-IDF) and fits a logistic regression, about ten lines of scikit-learn. We gave it 5 to 100 labeled examples per category.

| Method | Labeled messages needed | Right, of 150 | Time per message |
| --- | ---: | ---: | ---: |
| Word counting, 5 per category | 75 | 76.4% | about 1 ms |
| Word counting, 10 per category | 150 | 82.7% | about 1 ms |
| Word counting, 20 per category | 300 | 86.5% | about 1 ms |
| **DecisionGator, no training** | **0** | **88.7%** | **about 1 second** |
| Word counting, 50 per category | 750 | 90.0% | about 1 ms |
| Word counting, 100 per category | 1,500 | 91.3% | about 1 ms |

The word-counting rows are the average of five random picks of which messages got labeled. With 150 messages, a gap of a few points between two rows can be luck.

So the untrained model is worth somewhere between 300 and 750 labeled tickets. And once you have those, word counting catches up and is about a thousand times faster.

## What we would do

1. **Today, with no labels:** let a model that needs no training sort the tickets, and only trust it when it is sure. At 90% confidence or more, DecisionGator took 103 of the 150 messages on its own and got 101 right. Send the rest to a person or to your big model.
2. **Keep every answer.** The ones a person corrected are worth the most.
3. **At about 50 checked tickets per category, train the plain classifier.** Run it beside the first one for a while, compare where they disagree, then switch.
4. **Keep the slow path** for the tickets the classifier is unsure about, and for the category you invent next month, which has no labels again.

## Where the small model falls down

- **It is slow with many categories.** It reads the message once per category, so 15 categories cost 15 readings: about 1 second on a 12-thread server processor that was also busy with other work. For a flood of tickets that is too slow. For two or three categories, or a yes/no question, it is a fraction of that.
- **It mixes up near neighbors.** 10 of its 17 mistakes were "how much is my bill?" or "what was my last transaction?" sorted as "how much did I spend?". Two mistakes were confident ones (0.95 and 0.97): "what's the latest i can pay my cellular bill" was read as wanting to pay a bill, not asking when it is due.
- **This test is on the kind side.** The messages are short and tidy, and the open model DecisionGator was built from had seen other bank messages in its training (the Banking77 set, not this one). Real tickets ramble, and your categories may be stranger than a bank's. Try it on 100 of your own before believing any table, this one included.

We did not run a hosted LLM on these messages, so this page says nothing about how accurate one would be.

## Try it

```python
from decisiongator import choose_p

wants = ["to freeze their bank account", "to report fraud on their card", "to order new checks"]
ranked = choose_p("this charge is bs", "What does the customer want?", wants)
best, confidence = ranked[0]
```

[Run it in your browser](https://DecisionGator.com/try.html) on one of your own tickets first; nothing you type leaves the page. DecisionGator is free and open (Apache-2.0), and I make it, so weigh the advice with that in mind and [check the test yourself](https://github.com/CarlFreeAiEngineer/DecisionGator/blob/main/reports/ticket-categories.md): one script, public data, about three minutes.
