---
title: ChatGPT outage shows why small yes/no decisions belong inside your own program
date: 2026-12-10
story: N14
source: ARY News
source_title: ChatGPT web outage blocks existing chats as OpenAI deploys fix
source_url: https://arynews.tv/chatgpt-web-outage-blocks-existing-chats-as-openai-deploys-fix
summary: ChatGPT's web outage left thousands waiting on OpenAI's fix. A yes/no decision built into your own program has no outage that is somebody else's.
---

ChatGPT's web version stopped working for thousands of people, and many could not even open their old conversations. I make DecisionGator, and my view is that a program needing a small yes or no answer should never be stuck in that queue.

OpenAI confirmed problems with ChatGPT and Codex on its status page. The news report put it this way: "The company has already determined the cause of the errors affecting ChatGPT on the web and is deploying a fix." That is quick work. Everyone affected still had to sit and wait for it.

## Someone else's bad afternoon becomes yours

This outage hit people typing into a website. Now picture a program that hands the same kind of service a tiny question all day long, such as whether a customer's message is asking for an appointment. If that service goes dark, the question goes unanswered, and the person who wrote the program can only refresh a status page like everyone else.

The strongest case against me is simple. Outages like this are rare, they get fixed, and a giant model is smarter than a small one. Put up with the odd bad afternoon and you get better answers the rest of the time. For a person chatting with an assistant, I think that trade is fine. For a decision baked into your software, every lost hour lands on you, and you had no part in causing it or fixing it.

## A small model has weak spots, and here they are

DecisionGator runs on the computer's own processor. It needs no network, no account and no key, so there is no status page to check, and the text never leaves the machine.

It also makes mistakes. Version 0.4.1 answered 435 of 480 held-out yes/no test cases right in our own accuracy report.

That is 90.6%.

All of that test data was written by machines, so there is still no independent benchmark checked by people. Arithmetic and exact number limits are the weakest area, at 70%. In Python you can raise the bar so only answers it is at least 90% sure of count as yes, and send the unsure ones to a person.

What I do differently is put the decision in a file inside your program, where a wrong answer is fixed by adding an example and retraining with open data, and nobody else's outage can reach it.
