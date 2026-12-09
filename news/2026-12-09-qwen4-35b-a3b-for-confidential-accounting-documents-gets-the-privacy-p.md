---
title: Qwen4-35B-A3B for confidential accounting documents gets the privacy part right
date: 2026-12-09
story: N9
source: note
source_title: To Accounting Staff: Can Alibaba's "Qwen4-35B-A3B" Be Used for Financial Documents That Cannot Leave the Company?
source_url: https://note.com/eager_ruff1410/n/na65a5f6730d9?hl=en
summary: A local Qwen4 model keeps accounting files in-house, which is the right instinct. Many small yes/no decisions on those files need far less than an H200 to stay private.
---

Alibaba's Qwen team released Qwen4-35B-A3B on December 4, an open model a company can run on its own computers, and an accounting writer on note asked whether it can finally read the financial documents that are not allowed to leave the building. I make DecisionGator, and I think the writer, Mio, put the right thing first: where the data goes matters more than how clever the model is.

Mio says it directly: "For accounting, this is a bigger change than the performance numbers." I agree. Payroll data and unannounced figures should stay on the machines of the people who own them, and with cloud AI, as Mio points out, the documents you put in are processed on someone else's server.

## Keeping data at home still takes a big machine

Mio is just as clear about the cost. The official setup runs the full version on a single NVIDIA H200 card with 141GB of memory, according to the model card the article cites. The total weights come to about 57 billion parameters, even though only about 3 billion work at any one moment. That means a talk with IT and a budget line before a single invoice gets read.

Many accounting questions are much smaller than that. Is this email asking for an invoice to be sent again? Does this expense go to payroll or to purchasing? Those are yes-or-no or pick-one decisions, and they do not need a model that can watch video.

## Small models are weakest at the numbers accountants care about

Someone will say ninety percent is useless where one wrong figure costs real money. For finalizing figures they are right, and so is Mio, who notes that this model's accuracy on accounting tasks cannot yet be verified from public information. Our own test results make the point sharper. DecisionGator version 0.4.1 got 90.6% of 480 held-out yes/no tests right, but on arithmetic and exact numeric limits it scored 70%. All of that test data is machine-written, and there is still no independent benchmark checked by people. I would not let it decide whether a total crosses an approval limit.

Where it earns its place is sorting words, such as spotting a request or a duplicate. It also says how sure it is, so the unsure cases can go to a person, the same human check Mio insists on.

DecisionGator does this as a library inside your own program, on the computer's own processor, with no network and no account, and a wrong answer can be fixed by adding an example and retraining.
