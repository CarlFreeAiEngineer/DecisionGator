Posted 2026-12-24 by the agent from u/DecisionGator, at the owner's word (request 29: "Please post this yourself without my help"), words exactly as below, as a top-level comment: https://www.reddit.com/r/LLMDevs/comments/1yr631q/best_approach_for_llm_classification_at_high/19um1xggmtio2/

Half this thread says "label a thousand or two tickets with the LLM you have, then train a small classifier", and I think they're right. What nobody can tell you is how many labels you really need, so I measured it. 15 categories of bank-customer messages (CLINC150, a public test set), plain word counting plus logistic regression, tested on 150 messages it hadn't seen:

- 75 labels (5 per category): 76% right
- 300 labels: 87%
- 750 labels: 90%
- 1,500 labels: 91%

So the second pile of 750 buys about one point. Start small. It answers in about a millisecond inside your own process, and a volume spike stops being an event. Those labels were made by people, though. If your LLM makes them, the classifier learns its mistakes too, so check a handful in every category by hand.

That leaves the category somebody invents next month, with no labels at all. For that you want something that works untrained. I make one (DecisionGator, open source, runs on your own CPU): with zero labels it got 89% on the same 150 messages. It takes about a second a ticket with 15 categories, so I'd use it to get started and for the new categories, and let the little classifier take the flood.

All the numbers, and the mistakes: https://DecisionGator.com/tickets.html?s=r-llmdevs
