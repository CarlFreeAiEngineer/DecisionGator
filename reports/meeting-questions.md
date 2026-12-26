# Can it tell that somebody on a call just asked something?

Measured 2026-12-26 on version 0.4.1. The page for readers is https://DecisionGator.com/questions.html ([source](../website/questions.md)); every answer is in [meeting-questions.json](meeting-questions.json).

Why: two people building live-call helpers said they want a small model to notice questions, so that a large one wakes only then ([r/ollama](https://www.reddit.com/r/ollama/comments/1yjgrza/), 2026-12-12; [Hacker News](https://news.ycombinator.com/item?id=51053314), 2026-12-25). Our only earlier test was 16 lines we wrote ourselves.

**Data.** The ICSI Meeting Recorder Dialog Act corpus (Shriberg and others, 2004; CC BY 4.0), test meetings of [MRDA-Corpus](https://github.com/NathanDuran/MRDA-Corpus): real research meetings, typed out and labeled by people. From lines of four words or more (645 questions, 6,855 statements, 45 rhetorical questions), 150 questions and 150 statements drawn with a fixed seed, and all 45 rhetorical ones. The model and the word rule read them in lower case without punctuation. Both questions and the word rule were written before anything was scored ([script](../code/meeting_questions.py)).

| Asked how | Questions caught | False alarms on statements | Rhetorical let through |
| --- | ---: | ---: | ---: |
| Question mark, typed by a person | 150 of 150 | 1 of 150 | 40 of 45 |
| Word rule, no AI | 99 of 150 | 11 of 150 | 31 of 45 |
| "Is the speaker asking a question?" at 0.5 | 128 of 150 | 38 of 150 | 40 of 45 |
| The same at 0.9 | 112 of 150 | 9 of 150 | 38 of 45 |
| "Is the speaker asking something that needs an answer?" at 0.5 | 109 of 150 | 11 of 150 | 40 of 45 |
| The same at 0.9 | 95 of 150 | 3 of 150 | 27 of 45 |

- **At 0.9 it beats the word rule by a little:** 18 questions only the model caught, 5 only the rule caught (p = 0.01), with about as many false alarms.
- **At the default 0.5 it is too eager:** 1 statement in 4 is called a question.
- **It misses questions that live in the voice:** "false so we switch off with this", "well we can put uh this". On paper, without the question mark, they are statements.
- **It cannot tell rhetorical questions apart,** and asking about "needs an answer" hardly helps. Many of these 45 read like ordinary questions on paper too.
- **The question mark is not a fair rival.** A person who heard the voice typed it. How well a speech-to-text program places it was not measured.
- Time: 0.34 seconds a question (median) on a 6-core virtual machine.

In these meetings 86 of 1,000 such lines are questions. So per 1,000 lines the model at 0.9 would wake the large one about 119 times, 64 of them rightly; the word rule 124 times, 57 rightly; "needs an answer" at 0.9 about 73 times, 54 rightly.

Weak points: research meetings among colleagues in about 2000 to 2002, not sales calls; one run; short lines (under four words, such as "why?") left out.
