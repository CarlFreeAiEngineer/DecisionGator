A bouncer with a PhD is the right picture, and the rhetorical ones are the whole job. "Can you hear me?" is the most question-shaped line in any call, and it wants no answer.

Disclosure: I make DecisionGator, a small open-source yes/no model (435M parameters, about a tenth of your 4b) that runs inside your own program, no Ollama or server. Your post made me curious whether something that small holds up, so I ran your exact job on it this morning. Question: "Is the speaker asking a real question that expects an answer?", 16 lines I wrote to sound like call audio, plain CPU, under a second a line:

- Right: the real questions, including "Any idea what the churn was in November?" and "I was wondering whether you could tell me the burn rate." Right to say no to "Can you hear me?", "Who knows, right?", "Sorry, you're on mute" and "And the question is, what do we do next. Well, we hire."
- Wrong: "Why would anyone do that, honestly." (0.96 yes) and "Is it me, or is it cold in here?" (0.56). "I wonder if the runway got extended" came out yes (0.89), which for your use is arguably right.
- Spelling out the rule in extra instructions made it worse: it started saying yes to plain statements.

So 13 of the 15 clear lines, and the two misses are exactly the rhetorical cases you named. The small end isn't solved. I'd take u/Atsu416's route whatever you pick: log what your 4b decides on real calls and make those lines your test set before trusting anything smaller, mine included. If you collect the rhetorical misses, I'd love to see them; real-text failures like that are what I'm retraining it on right now.
