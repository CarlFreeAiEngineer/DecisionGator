"Train a small classifier" is the right answer with a hole in it: a classifier needs labeled tickets, and on day one you have none. So I measured where the line is, on 150 bank-customer messages in 15 categories (from CLINC150, a public test set).

Plain word counting plus logistic regression, about ten lines of scikit-learn:

- 5 labeled examples per category: 76% right
- 20 per category: 87%
- 50 per category: 90%, at about a millisecond a message

A small decision model with zero labels got 89%. It was sure (90% confidence or more) about 103 of the 150, and 101 of those were right.

So this is the order I'd do it in. Today, let something that needs no training sort the tickets, act only on the confident ones, and send the rest to the chat model you already have. Keep every answer a person has checked. At about 50 checked tickets per category, train the boring classifier and put it in front. Your volume spikes stop mattering, because it runs inside your own process.

I made the decision model in that test (DecisionGator, open source, runs on your own CPU). It reads the ticket once per category, so 15 categories took it about a second each. That's fine for getting started and wrong for a flood, which is why I'd still move to the classifier. All the numbers and the mistakes: https://DecisionGator.com/tickets.html?s=r-llmdevs

Do you have any tickets that were already routed by hand? A few hundred of those and you could skip the first step.
