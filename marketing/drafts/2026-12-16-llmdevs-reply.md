Place: Reddit, r/LLMDevs, from u/DecisionGator, as a comment. To be posted in the 2026-12-16 morning run, not today: 2 replies already went to r/LLMDevs on 2026-12-15, and the limit is 2 a day in one community. r/LLMDevs rules (read signed in, 2026-12-14): free, open projects may be shared; affiliation must be disclosed. Link code `r-llmdevs`.

Thread: "We fine-tuned Kev-4B to beat Jev on accuracy (96% vs 89%), yet wrong accepts jumped 4x in production" (u/Toemking, 2026-12-14), https://www.reddit.com/r/LLMDevs/comments/1yl0w2c/

Their words: "Our fine-tune made fewer mistakes overall, just way more confident ones that blew past the gate."

Reply:

Fewer mistakes, louder mistakes. That's the nastiest kind of upgrade, because every dashboard you'd normally look at says you won.

To add to the threshold point above: re-tune the gate on wrong accepts, not accuracy. Replay the last few thousand decisions, sort them by the model's confidence, and pick the cutoff where wrong accepts in the accepted slice hit your old 0.4%. Then compare the two models on how much each auto-accepts at that same 0.4%. If the fine-tune has to send more to the slow verifier than Jev did, that's the honest score, and it's the one your API bill cares about.

Disclosure: I make DecisionGator, a small open-source (Apache-2.0) decision model that runs locally and returns a probability per option, so I'm on the hook for the same question. Your post made me notice I've published accuracy (about 9 in 10 on our own synthetic tests) but never a wrong-accepts-at-a-gate number. That's going on my list. If you want to poke at it in the browser: https://DecisionGator.com/try.html?s=r-llmdevs
