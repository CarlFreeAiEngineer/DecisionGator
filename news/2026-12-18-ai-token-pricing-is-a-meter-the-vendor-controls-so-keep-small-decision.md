---
title: AI token pricing is a meter the vendor controls, so keep small decisions off it
date: 2026-12-18
story: N24
source: CIO
source_title: IT leaders have a new AI cost problem: What a token buys
source_url: https://www.cio.com/article/4262195/it-leaders-have-a-new-ai-cost-problem-what-a-token-buys.html
summary: AI vendors now decide how many tokens your task burns. A small yes/no decision in your program should be a function call with no meter at all.
---

AI vendors have started deciding for themselves how many tokens a task burns, so the cost of a job can rise while the price per token sits still. I make DecisionGator, and I think a small yes-or-no decision inside your program should never be on that meter at all.

## The bill moves even when the price stands still

Picture a CIO who signed for a fixed rate and built a budget around it. Starting in January, Microsoft's Dynamics 365 agents will use Copilot Credits based on how complex a task turns out to be, instead of a fixed charge per action. Nobody can know that before the task starts.

Frank Dickson of Dickson Research put it plainly. "A token price today is a taxi meter where the driver picks the route."

The details are worse than the picture. Nik Kale points to Microsoft's published Copilot Studio pricing, 2 credits for a response and 10 more if the agent chooses to use your data.

By Microsoft's own price list, that is six times the cost for one question.

If an agent fails a lookup three times before it works, you pay for all four tries. Anthropic kept the price per token for Claude Opus 4.7, while its own documentation says the new tokenizer turns the same text into up to 35% more tokens.

## A small decision can live off the meter

Large models keep getting cheaper and better. A fraction of a cent per call is nothing next to your time, and next year's model will beat anything small. For many jobs that is true. But a check your program runs a million times a day, such as whether a message asks for an appointment, is a dependency, and this article is a long list of what happens when someone else holds the terms of one. One consultant in it, Aman Mahapatra, now tells companies to demand 90-day notice of pricing changes and hard spending caps.

DecisionGator is a library file that runs on your own processor, with no account and no bill per call. It is small and it makes mistakes. On our held-out tests, version 0.4.1 got 90.6% of yes/no cases right. Told to act only when it was at least 90% sure, it accepted a third of 480 cases and got 2 of those wrong. On real public data, 2.5% to 20.5% of those confident yeses were wrong, so set that bar on your own traffic.
