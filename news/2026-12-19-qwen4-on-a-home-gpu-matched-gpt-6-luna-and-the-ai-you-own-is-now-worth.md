---
title: Qwen4 on a home GPU matched GPT-6 Luna, and the AI you own is now worth choosing
date: 2026-12-19
story: N28
source: XDA Developers
source_title: I gave Qwen4 and GPT-6 Luna the same task, and OpenAI should be worried about the model on my GPU
source_url: https://www.xda-developers.com/i-gave-qwen4-and-gpt-6-luna-the-same-task-and-the-model-running-on-my-gpu-came-ridiculously-close/
summary: A free model on a home graphics card matched OpenAI's cloud model and asked before deleting your data. The AI your software depends on should be yours.
---

An XDA Developers writer gave the same coding job to GPT-6 Luna, the cloud model OpenAI offers free users, and to Qwen4, an open model running on their own gaming graphics card, and the home model came out on top on a tiebreaker. We make DecisionGator, and we read it as good news for anyone who would rather own the AI their software leans on than rent it.

The job came from a small, familiar annoyance. The writer's subscriptions and standing orders are split between Barclays and Revolut, and each banking app only warns about charges on its own account. Money was leaving from two places and nothing showed the whole picture. They wanted one offline page that tracked every recurring payment.

## The fast cloud app would wipe your list without asking

Luna was quick. It returned a polished tracker in three and a half minutes, every number right to the cent. Then the writer found its flaw by accident. Delete a payment, or import a backup over your list, and it is gone at once, with no "are you sure?" In an offline app everything lives in the browser, so there is no cloud copy to save you.

Qwen4 took 13 and a half minutes, the article reports.

It was squeezed onto a 16GB card with the overflow spilling into system memory, and its app looked plainer. But its totals matched Luna's to the cent, and it asked before deleting a payment or letting an import overwrite the data. "I was hard-pressed to find a reason to pick the cloud model over Qwen," the writer concluded in XDA Developers.

The strongest case for Luna is real. It was four times faster, needed almost no setup and cost nothing, and next year's cloud model will likely be better still. But a free tier is a line on someone else's price list, and it can change on a day you did not pick. The model on the writer's card keeps working whatever OpenAI decides.

## Our own small model also stops when it is unsure

Asking before acting is the habit we care about most. DecisionGator answers yes or no with a probability attached. In our tests of version 0.4.1, on 480 machine-written cases, it acted only on answers it gave 0.9 or more. That covered a third of the cases, and 2 of those were wrong. The rest can go to a person.

We say where it slips, too. Arithmetic and exact number limits are its weak spot, right 70% of the time in our tests, so we would never let it add up your subscriptions.

DecisionGator runs on the computer's own processor with no account and no network, so the text you give it never leaves the machine.
