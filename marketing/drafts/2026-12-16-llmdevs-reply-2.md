Changed 2026-12-17 before any answer: the disclosure paragraph now adds the real-data result measured that morning (the gate is far looser on real, human-labeled text than on our synthetic tests), so the reply no longer quotes only the flattering number.

Place: Reddit, r/LLMDevs, from u/DecisionGator, as a comment. r/LLMDevs rules (read signed in, 2026-12-14): free, open projects may be shared; affiliation must be disclosed. At most 2 replies a day there: this one and request 11's reply together make 2 for the day they go up. The link goes to GitHub because DecisionGator.com's server was down on 2026-12-16 (u/DecisionGator's two replies with links from 2026-12-15 were still up a day later, read signed in).

Thread: "Are we overpaying for intelligence in machine-to-machine workflows?" (u/Ok-Buyer-9421, 2026-12-15, 3 comments), https://www.reddit.com/r/LLMDevs/comments/1yli18r/

Their words: "If a workflow requires thousands of semantic decisions, what matters is cost per correct decision, false approvals, latency and unnecessary escalations."

Reply:

Token price is the cost of the ingredients. The bill that actually hurts is the one false approval that pays out a claim it shouldn't have, and no pricing page lists that.

The way I'd make "cost per correct decision" concrete: put a gate on the model's confidence and price the three outcomes separately. Above the gate, the model acts alone: count those, and count the wrong ones (your false approvals). Below it, the case goes to the slow path, a bigger model or a person: that's your escalation cost. Then cost per correct decision = (model calls + escalations x their price + false approvals x what one costs you) / correct decisions. Two models with the same accuracy can land far apart on that, because it depends on how much each one can auto-accept before false approvals cross your limit. It only works if the confidence means something, so check calibration first: bucket the answers by stated probability and see if the 0.8 bucket is right about 8 times in 10.

Disclosure: I make DecisionGator, an open-source (Apache-2.0) yes/no model that runs inside your own program, no API, so this is my question too. And it bit me this week. On our own 480 machine-written test cases, a 0.9 gate auto-accepted a third of them and only 1.2% of those were false approvals. Then I ran the same gate on public, human-labeled data: 2.5% wrong among accepted movie reviews, 6.5% on SMS spam, and 20.5% on offensive tweets. Same model, same gate, up to 17 times more false approvals. So whatever your cost-per-correct-decision number is, measure the false approvals on your own real traffic, not on the test set the gate was tuned on. Tables and the script: https://github.com/CarlFreeAiEngineer/DecisionGator/blob/main/reports/public-benchmarks-v4.1.md
