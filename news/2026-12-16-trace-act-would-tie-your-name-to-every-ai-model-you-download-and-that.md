---
title: TRACE Act would tie your name to every AI model you download, and that is wrong
date: 2026-12-16
story: N22
source: openintelligence.foundation
source_title: We call upon Congress to protect open source and open-weight A.I.
source_url: https://openintelligence.foundation/protect-open-models/
summary: The TRACE Act would log the name of everyone who downloads or fixes certain AI models. Open models are how flaws get found and fixed; a register just scares off honest people.
---

A bill in Congress, the TRACE Act (H.R. 11301), would make websites collect the identity of anyone who uploads or downloads certain foreign-origin AI models, and keep records tying each person to the models they touch. I make DecisionGator, a small AI that programmers build into their own software, and I think this rule hits hardest the people doing the most careful work, the ones who open a model up and fix it.

## The fix is where the paperwork lands

Picture a programmer whose model keeps reading a polite cancellation as a request for an appointment. A closed service would give them a ticket number. With an open model they can add the example, retrain, and share a corrected copy. If the model they started from is on the bill's foreign list, that corrected copy is a derivative, and the bill reaches derivatives too. Their name gets written down on the way up, and again for everyone who downloads the fix.

The open letter puts it well: "Imagine being required to register your identity before reading a foreign scientific publication, downloading a mathematics textbook, or obtaining a computer programming manual."

The other side has a real case. Some models could help an attacker, and a government with no idea who holds them may feel blind. The letter itself grants the need to deal with misuse and national security. But a register of names stops nobody determined to do harm, since they will route around it. What it does reliably is make the honest student and the small shop think twice before downloading anything at all.

## Open is how you find the weak spots

My own numbers show why looking inside matters. Version 0.4.1 of DecisionGator answered 435 of 480 held-out yes/no test cases right.

That is 90.6%, from the accuracy report on our facts page.

It is weakest on arithmetic and exact number limits, at 70%, and I can tell you that only because the tests and the training data sit where anyone can read them. Every model that needs a signature to download is a model fewer people will check.

DecisionGator ships its weights, training data and recipes with no account to sign up for, so a wrong answer is yours to fix. The programmer with the misread cancellation should get to fix it on a Tuesday afternoon without their name going into anyone's register.
