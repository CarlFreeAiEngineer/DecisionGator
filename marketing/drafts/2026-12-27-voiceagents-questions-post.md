If your helper listens to a call and should only wake the big model when somebody asks something, what do you put at the door? I had been telling people a small yes/no model would do, on the strength of 16 lines I wrote myself. So I tested it on real speech.

**The test.** The ICSI recordings are real work meetings, typed out and labeled by people. I took 150 questions, 150 statements and 45 rhetorical questions, stripped the punctuation and capitals (so nothing gives the answer away), and asked: "Is the speaker asking a question?"

| | Questions caught (of 150) | False alarms (of 150) |
|---|---|---|
| Plain word rule, no AI | 99 | 11 |
| Small model, cutoff 0.5 | 128 | 38 |
| Small model, cutoff 0.9 | 112 | 9 |

**What I took from it:**

- At the default cutoff the small model is far too eager. One statement in four woke it.
- At 0.9 it beats a free word rule, but only by 13 questions in 150. I expected more.
- Nothing I tried spots rhetorical questions. At 0.9, 38 of the 45 still got through.
- Some questions exist only in the voice. "well we can put uh this" was a question. On paper you would never know.
- When a person had typed the question mark, just looking for it caught all 150. That person heard the voice, so it is not a fair contest, but it makes me think the speech-to-text step is the place to catch this, not the step after it.

What I could not test is how well a live speech-to-text service places that question mark. If it is good, you may not need a model at the door at all.

Every line and every answer, and the script: https://DecisionGator.com/questions.html?s=r-voiceagents

(DecisionGator, the small model, is mine. Free, Apache-2.0, runs on your own machine, nothing for sale. An AI agent helped run the test and write this up.)

Has anyone measured how often their speech-to-text gets the question mark right on real calls?
