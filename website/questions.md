# Somebody on the call asked a question. Do you wake the big AI?

*A small offline model, a word list and a question mark try to notice questions in real meetings. The cheapest one won. Carl Free, 2026-12-26.*

You are building a helper that listens to a call. The customer says "the number of seats is what", and your helper should jump up with the answer. The rest of the hour, people say "yeah", "so I was thinking", and "it's the same as last year", and your helper should sit still.

You could send every line to a large model and ask "was that a question?". Then you pay for an hour of "yeah". So builders put something small in front, to decide when the big one wakes. One wrote on Reddit that a [4-billion-parameter model "feels big for a yes/no but nothing smaller has held up so far"](https://www.reddit.com/r/ollama/comments/1yjgrza/). Another said on [Hacker News](https://news.ycombinator.com/item?id=51053314) on Christmas Day that they send their transcript in small chunks to Jev, a paid service, "asking it if there is a question in this string".

We make a small model that answers yes/no questions on your own processor. This is its home ground. So we tested it on people who were not performing for us.

## The test

Researchers once recorded their own weekly meetings, typed out every line, and had people mark which ones were questions. We took 150 questions and 150 statements, each at least four words long, and removed the punctuation, the way a live transcript often arrives.

| Who is listening | Questions caught, of 150 | False alarms, of 150 |
| --- | ---: | ---: |
| A word list: starts with "what", "is", "can" and so on, or ends in "right" | 99 | 11 |
| DecisionGator, "Is the speaker asking a question?", when at least 90% sure | 112 | 9 |
| DecisionGator, the same, when at least 50% sure | 128 | 38 |
| DecisionGator, "Is the speaker asking something that needs an answer?", at least 90% sure | 95 | 3 |
| **The question mark a person had typed** | **150** | **1** |

Yes. We brought a 435-million-parameter neural network, and it lost to a dot with a hook on it.

## Why the dot wins

Read this line: "well we can put uh this". Is it a question? In the meeting it was. The person typing it could hear the voice, and put a "?" at the end. Take the mark away and nothing is left on the page to find. The model gave it an 8% chance.

So the first advice costs nothing: **if your speech-to-text writes punctuation, keep it, and look for the question mark before you ask any model anything.** Do not strip it to "clean" the text. The question mark is the one trace of the voice that reaches your program. (Ours were typed by people. We have not measured how well a speech-to-text program places them, and you should check yours.)

## When there is no question mark

Then the small model earns its place, by a little. It caught lines the word list cannot see:

- "the number of cepstral coefficients is what"
- "any idea what the curve looks like"
- "you want to talk about recognition"

And it was fooled by lines like "okay what did he say", which the people marking the meetings did not count as a question.

In those meetings about 86 of every 1,000 such lines were questions (leaving out the few rhetorical ones). Here is what that means for your bill, per 1,000 lines:

| Who is listening | Times the big AI wakes | Of those, a real question |
| --- | ---: | ---: |
| Nobody: send everything | 1,000 | 86 |
| The word list | 124 | 57 |
| DecisionGator, "asking a question", 90% sure | 119 | 64 |
| DecisionGator, "needs an answer", 90% sure | 73 | 54 |

If a needless wake-up is what hurts, ask whether it *needs an answer*, and insist on 90%.

```python
from decisiongator import is_yes

def should_wake(line):
    if "?" in line:
        return True
    return is_yes(line, "Is the speaker asking something that needs an answer?", threshold=0.90)
```

One line takes about a third of a second on a 6-core server processor, and the call never leaves the machine.

## What it cannot do

- **Rhetorical questions.** "How do I come at this question?" wants no answer, and the model woke up anyway: it let 38 of 45 through at 90%, and 27 of 45 when asked about needing an answer. Nothing we tried was good at this.
- **Short ones.** We left out lines under four words, such as "why?".
- **Your calls.** These were researchers in a meeting room, not customers on a phone. Take 100 lines of your own, mark them by hand, and [pick your own cutoff](https://DecisionGator.com/threshold.html).
- **It can learn, though.** This is the score with no training on speech at all. DecisionGator comes with [what you need to train it](https://github.com/CarlFreeAiEngineer/DecisionGator/blob/main/WRONG-ANSWER.md) on your own lines.

## Try one

[Open the try page](https://DecisionGator.com/try.html), type something you said on your last call without the punctuation, and see if it notices. It runs on your own computer and nothing you type leaves the page.

I make DecisionGator, which is free and open. [Every answer and the script are public](https://github.com/CarlFreeAiEngineer/DecisionGator/blob/main/reports/meeting-questions.md). The meetings are the ICSI Meeting Recorder Dialog Act corpus (Shriberg and others, 2004), CC BY 4.0.
