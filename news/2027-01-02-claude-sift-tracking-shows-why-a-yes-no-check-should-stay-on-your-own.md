---
title: Claude Sift tracking shows why a yes/no check should stay on your own machine
date: 2027-01-02
story: N42
source: The Indian Express
source_title: Anthropic’s Claude privacy row deepens: What new tracking tools have researchers uncovered?
source_url: https://indianexpress.com/article/technology/artificial-intelligence/anthropic-sift-data-sharing-claude-privacy-controversy-umber-finch-11030344/
summary: Claude sent chat titles to a fraud vendor that did not need them. A yes/no check on someone's words can run on their own machine, and the words can stay there.
---

Anthropic sent Claude users' chat titles, page addresses and, in some cases, phone locations to an outside fraud service called Sift, and it has now admitted it. I make DecisionGator, and to me this is what happens when a small question, such as whether an account is fake, gets answered by shipping people's words to somebody else.

AI research scientist David Bellamy found it by going through the local cache of the Claude Desktop app on his Mac. There, according to The Indian Express, he saw the app sending plaintext chat titles, chat addresses, timestamped activity, device fingerprints and account IDs to Sift. Other developers checked his work. Enterprise customers were tracked too. Only people logged in with an @anthropic.com address were left out.

## The tracking went deeper than one vendor

A hidden component called Umber Finch, since disabled, looked at hardware identifiers, network settings and security setup.

It queried over 150 system-level attributes, the paper reports.

Axios reported a second one, Glistening Summit, that measured screens, memory and graphics chips. Anthropic conceded that Sift did not need all this data, and its head of engineering, Rahul Patil, apologized and promised to audit every vendor.

David Sacks, the venture capitalist and White House adviser on AI, went much further in a post on X: "The significance of Umber Finch and Sift is that Anthropic has already built the machinery for the Orwellian state."

## A private chat title was more than the job needed

Someone will say, with reason, that catching fake accounts means comparing one account against a great many others, and a single computer cannot see that crowd. Some of that work may well need a server. But a chat title is a summary of what a person asked in private, and Anthropic itself says it should never have gone out. Any check that wanted to read those words could have read them where they already sat and sent back only its answer.

Small models can do that kind of reading, with limits I would rather state than hide. On 500 public text messages, version 0.5.0 of DecisionGator sorted spam from real messages correctly 98.6% of the time, and the model it was built from had seen some spam before, so that number flatters it. Of the yeses it gave while at least 90% sure, 1 of 71 was wrong, which is why I tell people to test their own cutoff on their own texts.

DecisionGator answers a yes or no question inside your own program, on the computer's own processor, so the text never leaves the machine.
