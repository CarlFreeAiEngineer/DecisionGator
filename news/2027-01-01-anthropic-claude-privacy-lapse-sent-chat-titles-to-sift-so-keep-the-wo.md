---
title: Anthropic Claude privacy lapse sent chat titles to Sift, so keep the words at home
date: 2027-01-01
story: N41
source: Lokmat Times
source_title: Anthropic's Rahul Patil Apologises After Two Privacy Lapses Involving Claude AI
source_url: https://www.lokmattimes.com/national/anthropics-rahul-patil-apologises-after-two-privacy-lapses-involving-claude-ai-a525/
summary: Anthropic apologised after Claude chat titles went to fraud vendor Sift. A yes/no check on someone's words can run on their own machine, so the words never leave.
---

If you used Claude, the titles of your chats may have gone to a fraud-checking company you had never heard of. Anthropic says so itself, and as the maker of DecisionGator, I read it as one more reason a small yes-or-no decision about someone's words should be made on their own computer, where the words never have to travel.

The company is Sift, which Anthropic uses to spot fake accounts. According to Lokmat Times, it received chat titles and project names, and in some cases page addresses and limited mobile location information. A chat title can give away part of what a person asked. Anthropic admitted Sift did not need all of it, and Sift has agreed to delete it.

## Two slips in one week, and some users may have heard from outsiders first

That was the second incident. The first was a hidden part of Claude Desktop, called Umber Finch inside the company, that looked at hardware identifiers and network settings to catch fraud and people reselling access. Anthropic says it never touched conversations or files. It ran from December 15 to December 27.

Anthropic says it reached fewer than 10 per cent of personal accounts.

Nobody had told those people beforehand, and some may have learned about the incidents from outside sources before getting direct updates from the company. Rahul Patil, Anthropic's head of engineering, took it on himself. "I feel those deeply as the head of engineering, and I want to personally apologise for them," he said, as Lokmat Times reports. He wants people to use Claude without worrying about their personal information, and he has promised public privacy principles and a review of the company's outside vendors.

## A fraud check is a yes or no question

Strip it down and *is this account fake?* is a yes-or-no decision. So is *is this message spam?* Each one tempts a company to ship the raw material to someone else who answers it.

The strongest case against me goes like this. A small model on a laptop is weaker than a big service, and a check that runs on the user's own machine can be fooled by that user. The second half is fair, and for catching cheats a company may need its own view. But most of these decisions are about a person's text, and that text can be judged where it sits. On our own held-out test, which is machine-written, DecisionGator got 438 of 480 yes-or-no cases right. It also says how sure it is, so the unsure ones can go to a person, and it is sometimes wrong even when sure, which is why we tell people to test their cutoff on their own texts.

DecisionGator runs inside your program on the computer's own processor with no network at all, so the words stay on the user's machine.
