# Version 0.4.1 on public, human-labeled data

Every earlier DecisionGator test was written by a machine. This report measures the released 0.4.1 component on three well-known public datasets whose labels come from people (or, for movie reviews, from the critics' own fresh/rotten verdicts), with one plain question per dataset written before any result was seen. Run on 2026-12-17 on an Intel Linux x64 machine with the released Linux wheel, `decisiongator-0.4.1-py3-none-linux_x86_64.whl`.

## Results

| Dataset | Question | n | Accuracy (95% interval) | Balanced | Majority |
| --- | --- | ---: | ---: | ---: | ---: |
| SMS Spam Collection | Is this message spam? | 500 | 95.8% (93.7 to 97.2) | 97.0% | 85.2% |
| Rotten Tomatoes | Is this movie review positive? | 500 | 91.2% (88.4 to 93.4) | 91.4% | 53.6% |
| TweetEval offensive | Is this tweet offensive? | 500 | 79.4% (75.6 to 82.7) | 67.9% | 72.6% |

Picking one of several options with `choose` (run 2026-12-18, same machine and wheel, 300 cases each, the decision is the most likely option):

| Dataset | Question | Options | n | Accuracy (95% interval) | Balanced | Majority |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| AG News | What is this news article about? | 4 | 300 | 92.0% (88.4 to 94.6) | 91.9% | 31.7% |
| TREC question types | What kind of answer is this question asking for? | 6 | 300 | 68.3% (62.9 to 73.3) | 56.2% | 31.0% |

**TREC is the weak one.** It answers "a description, definition, reason or way" for every question that really asks for one (93 of 93), but also for 37 of 55 questions that ask for a thing, 7 of 38 that ask for a person and 8 of 44 that ask for a place; abbreviations are found 1 time in 6. So for this kind of question it leans hard toward one option, and its "balanced" score is 56.2%. AG News is strong in every class (Business the lowest at 85.9%).

"Balanced" is the average of the share of yeses answered yes and the share of noes answered no, so a model that always says no scores 50%. "Majority" is the accuracy of always giving the most common answer. The interval is the Wilson 95% interval for accuracy.

With a 0.9 gate (accept a yes only when `p_yes >= 0.9`, as in [the wrong-accepts report](wrong-accepts-v4.1.md)):

| Dataset | Accepted (coverage) | Wrong accepts, of all | Wrong, of accepted | Yeses accepted |
| --- | ---: | ---: | ---: | ---: |
| SMS Spam Collection | 15.4% (77) | 1.0% (5) | 6.5% | 72 of 74 |
| Rotten Tomatoes | 40.8% (204) | 1.0% (5) | 2.5% | 199 of 268 |
| TweetEval offensive | 8.8% (44) | 1.8% (9) | 20.5% | 35 of 137 |

The machine-written test let 1.2% of accepted yeses through wrongly at this gate. On real data it is 2.5% for reviews, 6.5% for spam and 20.5% for offensive tweets, so a gate tuned on the synthetic tests is too loose for real text.

## What it gets wrong

- **Spam.** It catches almost all spam (73 of 74) but calls 20 of 426 ordinary messages spam. The confident mistakes are short, informal texts that look a little like promotions or chain messages: "Will purchase d stuff today and mail to you. Do you have a po box number?", "Sir Goodmorning, Once free call me.", a "GUD MRNG" greeting.
- **Movie reviews.** Most errors are mixed reviews ("while nothing special, is pleasant, diverting and modest") or snippets that read negative but carry a positive label, because the label comes from the critic's overall verdict on the whole review, not from the sentence. Some of these labels would split human readers too.
- **Offensive tweets.** This is the weak result. It finds only 58 of 137 offensive tweets, and balanced accuracy (67.9%) shows it is only modestly better than chance at separating the two. The dataset's guidelines count any profanity as offensive ("7 fucking years", "album definitely worth the fucking wait"), which the plain question does not say and the model does not assume. It also misses political insults phrased as hashtags, and confidently flags some tweets that annotators did not mark ("#Conservatives are always revolting"). Some of these labels are debatable. Telling the model the rule with the `criteria` argument would likely help, but that was not tried here (see below).

## Datasets and licenses

| Dataset | Source (pinned) | Split used | Size | License |
| --- | --- | --- | ---: | --- |
| SMS Spam Collection | UCI Machine Learning Repository, dataset 228 | whole set | 5,574 | CC BY 4.0 |
| Rotten Tomatoes | Hugging Face `cornell-movie-review-data/rotten_tomatoes`, revision `aa13bc2` | test | 1,066 | as published by Pang and Lee (2005), research use |
| TweetEval offensive (OLID) | GitHub `cardiffnlp/tweeteval`, commit `4fbd22c` | test | 860 | research use; see the TweetEval and OLID terms |

File checksums are recorded in the saved results. The SMS collection has no official test split, so the sample is drawn from the whole set.

## Sampling and method

- 500 cases per dataset, drawn with Python's `random.Random("20261217-<dataset>").sample`, then sorted. The case numbers (rows in the source file) and every probability are saved in [public-benchmarks-v4.1/](public-benchmarks-v4.1/) (texts are not copied into this repository).
- One fixed question per dataset, shown in the table, written before any result was seen. No other wording was tried, on these cases or on any other sample, and no `criteria` were given. The decision is `p_yes >= 0.5`.
- The text was passed exactly as in the source, with no cleaning.
- `uv run --no-project --with released/python/decisiongator-0.4.1-py3-none-linux_x86_64.whl --script code/public_benchmarks.py --data /tmp/dg-public-data --only sms_spam --only rotten_tomatoes --only tweet_eval_offensive` reproduces the run (about 6 minutes per dataset here); `uv run --no-project --script code/public_benchmarks.py --report-only` reprints the tables from the saved results. Results on a Mac can differ on a few borderline cases (see [the 0.4.1 report](accuracy-v4.1.md)).

## Honest caveats

- **The foundation model has seen two of these datasets.** DecisionGator 0.4.1 is fine-tuned from `MoritzLaurer/deberta-v3-large-zeroshot-v2.0`. Its model card says that model was trained on up to 500 examples per class from the training data of a list of public datasets, which includes Rotten Tomatoes and SMS Spam ([list](https://github.com/MoritzLaurer/zeroshot-classifier/blob/7f82e4ab88d7aa82a4776f161b368cc9fa778001/v1_human_data/datasets_overview.csv)). For Rotten Tomatoes that was the training split, not the test split used here, but the task is familiar to it. For SMS Spam there is no official split, so some of the 500 messages sampled here may have been among its training examples. Treat those two numbers as optimistic. TweetEval and OLID are not on that list, so the offensive-tweet result is the cleanest one, and it is the weakest.
- **DecisionGator's own training data does not contain them.** The dataset names do not appear in `data/`, `training/` or `tests/`, and none of the first 30 characters of the 1,500 sampled texts appear there either.
- **Not a comparison with other tools.** No other model was run on these samples. Published zero-shot results for the foundation model, measured differently (F1, full test sets, its own prompt), are on its model card.
- **AG News is on the foundation model's training list too** (its training split), so its number is optimistic in the same way. TREC is not.
- 500 cases per dataset gives intervals of about plus or minus 2 to 4 points.
