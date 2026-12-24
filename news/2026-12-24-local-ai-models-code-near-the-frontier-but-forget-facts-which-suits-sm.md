---
title: Local AI models code near the frontier but forget facts, which suits small decisions
date: 2026-12-24
story: N32
source: Tech Times
source_title: Local AI Models Code Within Months of Frontier but Recall Facts Like 28-Month-Old Ones, Epoch Finds
source_url: https://www.techtimes.com/articles/332960/20261224/local-ai-models-code-within-months-frontier-recall-facts-like-28-month-old-ones-epoch-finds.htm
summary: Laptop AI now codes near the frontier but recalls facts like mid-2024. A yes/no decision about your own text needs no trivia, so it belongs inside your program.
---

You spend $3,299 on a laptop, load the best open model that fits, and it writes code like a top model from five to seven months ago. Then you ask it a simple fact and it answers like a model from mid-2024. I make DecisionGator, and I think that gap is good news for any program that only needs small decisions.

Epoch AI reported on Dec. 22 that models small enough for a 48GB MacBook Pro stay close behind on coding and fall far behind on facts.

On facts, the lag is about 28 months, by Epoch's measure.

The best small open model, Alibaba's Qwen4 35B-A3B, scores 12.9% on Epoch's fact test. Waiting will not fix it. Across 29 models, size explained about 73% of the recall scores and release date about 2%.

## Small models reason well and remember little

Tech Times put the result simply: "a laptop model can work through code and technical problems, but it needs search or documents for anything that depends on trivia."

A yes or no about a piece of text needs no trivia. Ask "Is this person asking for an appointment?" and the answer sits in the message itself. Most of what software needs from AI looks like that.

The big hosted models still lead, and by Epoch's numbers the lead is growing, 13.5 index points a year for small open models against 17.2 for the frontier. If your job needs that, use them. But a decision your program makes a million times a day is a dependency, and leaning on someone else's prices and servers is a risk you chose. On your own machine, the text stays put.

## Ninety percent still means some wrong answers

Our weak spots come first. Version 0.4.1 got 435 of 480 held-out yes/no cases right, 90.6%, on synthetic, machine-written tests, and arithmetic and exact number limits are its weak spot, at 70%. On the hard questions of JevBench, an independent benchmark, it got 16 of 111, since 82 were longer than it can read. Of the 73 answers it was at least 90% sure of, 72 were right.

Real data is rougher. On human-labeled public sets, 2.5% to 20.5% of the yeses it gave with that much certainty were wrong. Set your own cutoff on your own traffic, and send the unsure cases to a person.

DecisionGator does that one small job as a library inside your program, offline, with no account and no bill per call, and when it gets one wrong you add an example and retrain.
