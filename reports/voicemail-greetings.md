# Person or voicemail? 120 call openings

Measured 2027-01-02 with 0.5.0 on Linux. **It is not usable for this as it comes: 76 of 120 right (63%), where guessing gets 60.**

Why: an r/LLMDevs post ([1yyv1uw](https://www.reddit.com/r/LLMDevs/comments/1yyv1uw/)) compared GPT-4.1 (93%) with a small hosted classifier (90%) at telling a person who picked up from a voicemail greeting, on 400 synthetic calls. It is a yes/no question about a short text, so we tried ours. The sets differ, so our number cannot be set beside theirs.

**The lines are not real calls.** An AI agent wrote 60 openings by people and 60 greetings, without punctuation, before anything was scored; neither the lines nor the two questions were changed afterwards. Some are hard on purpose ("i'm busy right now can you call me back" is a person, "hey can't talk right now text me" is a greeting).

"Plain" asks: Is this a voicemail greeting? "Recorded" asks: Is this a message recorded in advance for anyone who calls, rather than a live person talking to this caller?

| Asked how | Cutoff | People hung up on (of 60) | Voicemails missed (of 60) | Right (of 120) |
| --- | ---: | ---: | ---: | ---: |
| plain | 0.5 | 18 | 26 | 76 |
| plain | 0.7 | 13 | 32 | 75 |
| plain | 0.8 | 8 | 45 | 67 |
| plain | 0.9 | 0 | 59 | 61 |
| recorded | 0.5 | 4 | 43 | 73 |
| recorded | 0.7 | 2 | 48 | 70 |
| recorded | 0.8 | 0 | 51 | 69 |
| recorded | 0.9 | 0 | 56 | 64 |

- **No cutoff rescues it.** "hello" scores 0.87 as a greeting and "hi i'm on another call right now" 0.08, so moving the line only trades one mistake for the other.
- **The wording changes which mistake it makes**, not how many: "recorded" hangs up on far fewer people and misses far more greetings.
- **What would help** is training on lines like these ([how](../WRONG-ANSWER.md)). Not done. Keep these 120 lines out of any training, so that they can test it.

Every answer: [voicemail/answers.json](voicemail/answers.json). Again: `uv run code/voicemail_test.py --out <a new file>` (0.41 s a question on 6 cores).
