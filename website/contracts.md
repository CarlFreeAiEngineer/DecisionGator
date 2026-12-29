# Our model misread one contract question in four. So we sent it to law school for an hour and a half.

*What it takes to teach a small offline yes/no model one kind of document: 1,264 examples, one rented GPU, and a table of what it cost elsewhere. Carl Free, 2026-12-27; numbers of the released version 0.5.0 since 2026-12-29.*

A confidentiality agreement says its rules do not apply to information which "has been received from someone else who owes no duty of confidence in relation to it."

One question: does the text allow you to get similar information from someone else?

You said yes. Our model said no, at 27% sure of a yes. It was built to read customer messages, and nobody texts a barber in that language. We asked it 160 questions about real contracts, half of them yes and half no, and it got 120 right: **three in four, when a coin gets two in four**. On longer passages it got 111.

You would not let that near a contract. We told people not to. Then we did what our own help page says to do when it is wrong: we gave it examples and trained it again.

## Before and after

| 160 questions about contracts it had never seen | Before | After |
| --- | ---: | ---: |
| Short passage (about 190 tokens) | 75.0% | **91.2%** |
| Long passage (about 430 tokens) | 69.4% | **90.6%** |
| Answers that were at least 90% sure of a yes, short passages | 28, of which 3 wrong | 68, of which 2 wrong |

The question about getting it from someone else? It now says yes, at 95%.

It is not only right more often. It dares to be sure more than twice as often, and is wrong less often when it does. That matters more than the score, because the sure answers are the ones a program can act on alone.

## What it took

1. **1,264 examples.** A passage, a plain question, yes or no. We did not write them: people had marked 607 real agreements for a public research set, [ContractNLI](https://stanfordnlp.github.io/contract-nli/), and we cut those into passages.
2. **As many yes as no for every question.** Otherwise it learns to answer from the question and stops reading.
3. **Every passage twice, once short and once long,** with the same proof inside. This is what taught it to read twice as much text without getting lost.
4. **About an hour and a half on one rented GPU,** an A100 in Google Colab. We trained two copies and averaged them, which cancels some of the luck.

## What it did not fix

- **One question got no better.** "Does the text say that confidential information must be marked or identified as confidential?" was right 13 times of 20 before and 12 after. Training is not magic, and an average hides this. Look at each question.
- **It knows sixteen questions.** The contracts in the test were new to it, but the kinds of question were the ones it had practiced: copies, employees, reverse engineering, what survives the end. Ask about payment terms and expect less.
- **One in eleven is still wrong.** Use it to sort a pile and to find the page. Let a person read the page.

## What it cost elsewhere

Teaching a model one thing can make it forget another, so we ran every other test again.

| Test | Before | After |
| --- | ---: | ---: |
| Our main test, 480 questions | 90.6% | 91.2% |
| SMS spam, labeled by people | 95.8% | 98.6% |
| Offensive tweets, labeled by people | 79.4% | 83.8% |
| Movie reviews, labeled by people | 91.4% | 91.2% |

(This training also held other new examples, on spam, insults and picking from a list, so not every gain here comes from the contracts.)

One thing got worse. Outside contracts, the new model is sure more often, and some of that sureness is wrong: of the offensive tweets it was at least 90% sure about, 25 of 105 were not offensive (before: 9 of 44), and on our main test 5 of 188 sure yeses were wrong (before: 2 of 161). We had written down beforehand that nothing may get worse, so by our own rule it falls short. We released it all the same, as version 0.5.0, because it is right more often. **If your program acts on "90% sure", test that number on your own texts and set it again.**

## Get it

It is the released version, 0.5.0. For Python on Linux x64 (on an Apple silicon Mac end it in `macosx_14_0_arm64.whl`, on Windows x64 in `win_amd64.whl`):

```text
pip install https://DecisionGator.com/files/0.5.0/python/decisiongator-0.5.0-py3-none-linux_x86_64.whl
```

For Node.js, `npm install decisiongator`. It reads up to 512 tokens at once, about 380 words, twice what version 0.4.1 took. On an 8-core server a short text took 0.15 seconds and one of about 450 tokens 2.5.

## Do it with your question

Contracts were our example. Yours may be returns, symptoms, defects or complaints about the parking. The score you get on day one is where it starts, not where it ends. [How to add examples and retrain](https://github.com/CarlFreeAiEngineer/DecisionGator/blob/main/WRONG-ANSWER.md) needs one text file and one notebook, and the model that comes out is yours, on your own machine.

Before you train anything, find out whether you need to: [open the try page](https://DecisionGator.com/try.html), paste a text of your own and ask your question. Nothing you type leaves the page.

I make DecisionGator, which is free and open. An AI agent ran the training and helped write this. [Every answer before](https://github.com/CarlFreeAiEngineer/DecisionGator/blob/main/reports/longer-input-contracts.json), [every answer after](https://github.com/CarlFreeAiEngineer/DecisionGator/blob/main/reports/longer-input-contracts-v16.json) and [the training examples](https://github.com/CarlFreeAiEngineer/DecisionGator/blob/main/data/contracts-v1.md) are public. ContractNLI is by Yuta Koreeda and Christopher D. Manning (2021), CC BY 4.0, cut and reworded here.
