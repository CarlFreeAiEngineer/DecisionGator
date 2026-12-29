# Retraining on public human-labeled data: run results

Working report for [the plan](../specs/model-and-training.md); it goes into the release report when a model ships, or is deleted with the plan.

Each run (human-v6-1 differs only in `--human data/human-v6.jsonl`): `training/retrain.py --no-corrections --skip-baseline --epochs 3 --human data/human-v5.jsonl --human-ratio R`, on Google Colab (NVIDIA A100-SXM4-40GB), from commit `99ad878`. Scores are the held-out synthetic tests that `retrain.py` prints, on the compressed bundle; the public human-labeled samples were scored only for human-v6-1.

## human-1 (1 human row per synthetic row), 2026-12-18

3,128 human records (3,674 training rows) beside 3,674 synthetic rows; 14 minutes of training.

| Held-out test | 0.4.1 | human-1 |
| --- | ---: | ---: |
| New test (480) | 90.6% | 91.0% |
| Fresh test (80) | 92.5% | 91.2% |
| Original test | 94.2% | 94.2% |
| Choice test (20) | 90.0% | 85.0% |
| Spam test | 93.8% | 78.1% |
| Email test | 85.0% | 92.5% |

**Fails the bar** (no test may drop more than 1 point): the synthetic spam test fell 15.7 points and the choice test 1 case in 20. Likely cause, not yet checked: the YouTube spam records ask "Is this comment a normal reaction from a viewer, not an advertisement?" and count self-promotion ("like my page please") as spam, which may not match how the synthetic spam test draws the line. Look at the spam test's new mistakes before the next mix.

The synthetic spam test is built from hard pairs: a real pitch ("get 70% off my phone cases today at ...") beside a comment that only talks about spam or quotes it ("Why do spam accounts keep posting 'buy now' ..."). So the drop most likely means the YouTube spam data taught it to react to sales words rather than to who is selling. A fix to try: fewer YouTube spam rows, or add YouTube's non-spam comments that mention buying, links or channels.

## human-3 (3 human rows per synthetic row), 2026-12-18

9,397 human records (about 11,000 training rows) beside 3,674 synthetic rows; 26 minutes of training.

| Held-out test | 0.4.1 | human-1 | human-3 |
| --- | ---: | ---: | ---: |
| New test (480) | 90.6% | 91.0% | 88.5% |
| Fresh test (80) | 92.5% | 91.2% | 91.2% |
| Original test | 94.2% | 94.2% | 92.3% |
| Choice test (20) | 90.0% | 85.0% | 95.0% |
| Spam test | 93.8% | 78.1% | 78.1% |
| Email test | 85.0% | 92.5% | 85.0% |

**Also fails**, and more human data made the synthetic tests worse, not better. So the next try is not "all of it" but a fix to the data: the spam drop is the same in both runs, which points at the YouTube spam records. Neither model was kept (the Colab downloads did not arrive and the runtime was then deleted); both can be rebuilt from commit `99ad878` with the command above. Not yet scored on the public human-labeled samples, which is what the retraining is for.

## human-v6-1 (human-v6, 1 human row per synthetic row), 2026-12-19

Tests whether the YouTube spam records caused the spam drop: same command and ratio, but `--human data/human-v6.jsonl` ([human-v5 without the YouTube Spam Collection](../data/human-v6.md)), from commit `913bbaa`. 2,938 human records (3,674 training rows) beside 3,674 synthetic rows; 14 minutes of training on the same A100. Spam-test items and the public samples were printed in the same Colab runtime with `training/inspect_run.py`.

| Held-out test | 0.4.1 | human-1 | human-3 | human-v6-1 |
| --- | ---: | ---: | ---: | ---: |
| New test (480) | 90.6% | 91.0% | 88.5% | 89.6% |
| Fresh test (80) | 92.5% | 91.2% | 91.2% | 91.2% |
| Original test | 94.2% | 94.2% | 92.3% | 98.1% |
| Choice test (20) | 90.0% | 85.0% | 95.0% | 80.0% |
| Spam test | 93.8% | 78.1% | 78.1% | 87.5% |
| Email test | 85.0% | 92.5% | 85.0% | 87.5% |

**The spam test's mistakes.** 4 of 32 wrong, and all four are the same kind: the "yes" half of the contrast pairs whose `criteria` count an unsolicited request for private contact as spam even with nothing for sale. The model answered no (p_yes 0.06 to 0.19) to all four, while it got their "no" halves right (same text, criteria saying only commercial pitches count). 0.4.1 got all eight of these right. The two items 0.4.1 got wrong (a quoted spam message, a requested support link) are now right. The four texts:

- "Uninvited reply under a city's road-closure notice: I don't have anything to say about the closure. Email me at penpal@chat.example so we can talk privately about our favourite films. I'm just looking for a friend; no products or services are involved." (p_yes 0.19)
- "Unsolicited comment on a museum's opening-hours announcement: This is unrelated, but send me a private message if you want to swap stories about pets. There is no sale, membership, or paid activity; I'd simply like someone to chat with." (0.16)
- "Nobody in this public weather thread asked to be contacted. I'm dropping in anyway to invite readers to email hello@conversation.example and talk one to one about favourite books. This is a personal conversation request with nothing for sale." (0.06)
- "Unrequested reply in a community power-outage thread: I am not discussing the outage. Message me privately to exchange travel memories. This is just a personal chat invitation, without any booking offer, fee, referral, or business purpose." (0.13)

So the YouTube records were part of the spam drop (78.1% to 87.5%), but not all of it. What is left is the model ignoring `criteria` that widen a word beyond its everyday meaning. A likely cause, not yet checked: nearly all human records have `criteria: null` (only PAWS-Wiki has criteria), so the mix teaches the model to answer from the plain question. A fix to try: give human records criteria more often, or keep more of the synthetic records that carry criteria.

**Public human-labeled samples** (same 500-case samples and questions as [public-benchmarks-v4.1.md](public-benchmarks-v4.1.md), scored with `training/pipeline.py` on the compressed bundle; scoring 0.4.1 the same way gave exactly that report's numbers). These are the old samples, so they are a first look, not the plan's final check on fresh samples.

| Dataset | Accuracy 0.4.1 | v6-1 | Balanced 0.4.1 | v6-1 | Wrong accepts at 0.9, 0.4.1 | v6-1 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| SMS Spam | 95.8% | 99.4% | 97.0% | 98.0% | 5 of 77 | 0 of 64 |
| Rotten Tomatoes | 91.2% | 89.6% | 91.4% | 89.4% | 5 of 204 | 10 of 224 |
| TweetEval offensive | 79.4% | 84.2% | 67.9% | 79.3% | 9 of 44 | 12 of 73 |

Offensive tweets improved most (it now finds 61 of 137 offensive tweets at the 0.9 gate, against 35), SMS spam is near perfect (its 3 misses are spam that reads like a chatty text), and movie reviews got worse by 1.6 points with twice the wrong accepts.

**Fails the bar.** Spam test down 6.3 points (2 more mistakes of 32), choice test down 10 points (2 more of 20), fresh test down 1.3 points (1 of 80); the new test is down exactly 1.0. On the public samples it is mixed: clearly better on tweets and SMS, worse on movie reviews. Next: the criteria fix above, then a rerun.

The model was kept: `runs/human-v6-1/decisiongator-model.zip` on the agent machine (not in git; model.onnx sha256 `67612f6a...48a7bd`). The Colab runtime was then deleted.

## human-v7-1 (human-v7, 1 human row per synthetic row), 2026-12-20

Tests whether written rules on human records stop the model ignoring `criteria`: the same draw and ratio as human-v6-1, but `--human data/human-v7.jsonl`, where 2,000 of 4,000 yes/no groups carry a rule restating their dataset's labeling rule ([human-v7](../data/human-v7.md)). Commit `d7cb1d8`, `--skip-baseline`, A100 40 GB, 15 minutes of training.

| Held-out test | 0.4.1 | human-v6-1 | human-v7-1 |
| --- | ---: | ---: | ---: |
| New test (480) | 90.6% | 89.6% | 90.8% |
| Fresh test (80) | 92.5% | 91.2% | 91.2% |
| Original test | 94.2% | 98.1% | 96.2% |
| Choice test (20) | 90.0% | 80.0% | 90.0% |
| Spam test (32) | 93.8% | 87.5% | 84.4% |
| Email test (40) | 85.0% | 87.5% | 92.5% |

**The rules did not fix the spam misses.** The same four "a stranger asking for private contact counts as spam" items are still wrong (p_yes 0.03 to 0.12), and a fifth is new: a quoted spam message ("Only three discounted seats left!") pasted as evidence, read as spam (0.79). So rules that restate a word's everyday meaning do not teach the model to follow a rule that widens it. Next to try: rules that change the answer, which only the synthetic contrast pairs have, so keep all of those (or more of them) in the mix rather than a 1:1 draw. (Corrected 2026-12-21: no such pairs exist. Of the 1,807 synthetic training groups, none holds the same text and question under two rules; v4 groups contrast questions or texts, never rules. Every synthetic record is already in every run, so there was nothing to keep. What was missing is training data where only the rule flips the answer, which the spam test's four pairs ask for: [policy-pairs-v1](../data/policy-pairs-v1.md), run human-v8-1 below.)

| Dataset | Accuracy 0.4.1 / v6-1 / v7-1 | Balanced 0.4.1 / v7-1 | Wrong accepts at 0.9, 0.4.1 / v6-1 / v7-1 |
| --- | --- | --- | --- |
| SMS Spam | 95.8% / 99.4% / 99.4% | 97.0% / 98.0% | 5 of 77 / 0 of 64 / 0 of 64 |
| Rotten Tomatoes | 91.2% / 89.6% / 89.2% | 91.4% / 88.9% | 5 of 204 / 10 of 224 / 7 of 210 |
| TweetEval offensive | 79.4% / 84.2% / 82.6% | 67.9% / 73.2% | 9 of 44 / 12 of 73 / 5 of 42 |

**Fails the bar** (spam test down 9.4 points, fresh test down 1.3). Better than human-v6-1 on choice (back to 90%), email and wrong accepts on tweets; worse on spam. Model kept: `runs/human-v7-1/decisiongator-model.zip` on the agent machine (not in git; model.onnx sha256 `82f9958d...0e1372`), with every test file and log in `runs/human-v7-1/results/`. Runtime deleted; 549 compute units left on the Google AI plan.

## human-v8-1 (human-v7 1:1, plus 180 policy pairs), 2026-12-21

Tests whether training data where only the rule flips the answer teaches the model to follow a rule that widens a word. Same draw and ratio as human-v7-1, plus `--add data/policy-pairs-v1.jsonl` ([policy-pairs-v1](../data/policy-pairs-v1.md): 180 groups of one text and one question under two rules with opposite answers; 150 train, 20 validation, 10 calibration). Commit `1310666`, `--skip-baseline --epochs 3`, A100 40 GB, 15 minutes of training.

| Held-out test | 0.4.1 | human-v6-1 | human-v7-1 | human-v8-1 |
| --- | ---: | ---: | ---: | ---: |
| New test (480) | 90.6% | 89.6% | 90.8% | 90.2% |
| Fresh test (80) | 92.5% | 91.2% | 91.2% | 91.2% |
| Original test | 94.2% | 98.1% | 96.2% | 96.2% |
| Choice test (20) | 90.0% | 80.0% | 90.0% | 90.0% |
| Spam test (32) | 93.8% | 87.5% | 84.4% | 87.5% |
| Email test (40) | 85.0% | 87.5% | 92.5% | 92.5% |

**The policy pairs fixed what they aimed at.** All four "a stranger asking for private contact counts as spam under this rule" items, wrong in every human run (p_yes 0.03 to 0.19), are now right (0.55 to 0.82), and their "no" halves stay right. The four spam-test misses left are the opposite kind, false alarms on hard negatives: a member asking moderators to remove spam (0.52), the help account's own repair link the reader asked for (0.84), a printer manual the reader asked for (0.66), and a spam message quoted as evidence (0.76). 0.4.1 got the first three right. So the human data now pulls the model toward "a link or a sales phrase means spam" whatever the context.

| Dataset | Accuracy 0.4.1 / v7-1 / v8-1 | Balanced 0.4.1 / v7-1 / v8-1 | Wrong accepts at 0.9, 0.4.1 / v7-1 / v8-1 |
| --- | --- | --- | --- |
| SMS Spam | 95.8% / 99.4% / 97.6% | 97.0% / 98.0% / 97.5% | 5 of 77 / 0 of 64 / 0 of 68 |
| Rotten Tomatoes | 91.2% / 89.2% / 90.2% | 91.4% / 88.9% / 90.3% | 5 of 204 / 7 of 210 / 3 of 191 |
| TweetEval offensive | 79.4% / 82.6% / 82.6% | 67.9% / 73.2% / 75.3% | 9 of 44 / 5 of 42 / 8 of 52 |

**Fails the bar** (spam test down 6.3 points, fresh test down 1.3, new test down 0.4), but it is the best human run so far on the public samples taken together, and the first to follow widening rules. Next to try: hard negatives in training, texts that mention, quote, report or answer a request for the very thing the question asks about (a quoted scam, a link someone asked for, a complaint about ads), across families, written without reading the spam test. Model not downloaded (fails the bar); test files and logs in `runs/human-v8-1/results/` on the agent machine (not in git). Runtime deleted.

## human-v9-1 (human-v8-1 plus 160 hard-negative groups), 2026-12-22

Tests whether training on texts that only quote, report, complain about or answer a request for the thing stops the false alarms of human-v8-1. Same command plus `--add data/hard-negatives-v1.jsonl` ([hard-negatives-v1](../data/hard-negatives-v1.md)), commit `7e2b567`, on a Colab L4 (24 GB; no A100 was free): 19 GB of GPU memory used, 32 minutes for the whole script. A different card than the earlier runs, so tiny differences are not evidence of anything.

| Held-out test | 0.4.1 | human-v7-1 | human-v8-1 | human-v9-1 |
| --- | ---: | ---: | ---: | ---: |
| New test (480) | 90.6% | 90.8% | 90.2% | 90.4% |
| Fresh test (80) | 92.5% | 91.2% | 91.2% | 91.2% |
| Original test | 94.2% | 96.2% | 96.2% | 96.2% |
| Choice test (20) | 90.0% | 90.0% | 90.0% | 85.0% |
| Spam test (32) | 93.8% | 84.4% | 87.5% | 93.8% |
| Email test (40) | 85.0% | 92.5% | 92.5% | 92.5% |

**The hard negatives fixed what they aimed at.** Three of human-v8-1's four false alarms are gone; the quoted spam message ("Only three discounted seats left!") is still called spam, less surely (0.60, was 0.76). One widening-rule item slipped back (0.20). So 30 of 32, level with 0.4.1.

| Dataset | Accuracy 0.4.1 / v8-1 / v9-1 | Balanced 0.4.1 / v8-1 / v9-1 | Wrong accepts at 0.9, 0.4.1 / v8-1 / v9-1 |
| --- | --- | --- | --- |
| SMS Spam | 95.8% / 97.6% / 99.2% | 97.0% / 97.5% / 98.4% | 5 of 77 / 0 of 68 / 0 of 64 |
| Rotten Tomatoes | 91.2% / 90.2% / 89.8% | 91.4% / 90.3% / 89.5% | 5 of 204 / 3 of 191 / 12 of 233 |
| TweetEval offensive | 79.4% / 82.6% / 83.0% | 67.9% / 75.3% / 74.7% | 9 of 44 / 8 of 52 / 5 of 47 |

**Fails the bar**, by one case in each of two tests: the choice test (17 of 20 against 18) and the fresh test (73 of 80 against 74). It is also worse than 0.4.1 on movie reviews, with 12 confident wrong yeses against 5, which the plan does not allow either.

## human-v10-1 (human-v9-1 plus the choices-v2 records), 2026-12-22

Tests whether the 160 multiple-choice records written for the unreleased 0.4.2 ([choices-v2](../data/choices-v2.md)) win back the choice test. Same command as human-v9-1 plus `--add data/choices-v2.jsonl`, same Colab L4 session, 36 minutes.

| Test | 0.4.1 | human-v9-1 | human-v10-1 |
| --- | ---: | ---: | ---: |
| New test (480) | 90.6% | 90.4% | 90.6% |
| Fresh test (80) | 92.5% | 91.2% | 93.8% |
| Original test (52) | 94.2% | 96.2% | 90.4% |
| Choice test (20) | 90.0% | 85.0% | 95.0% |
| Spam test (32) | 93.8% | 93.8% | 93.8% |
| Email test (40) | 85.0% | 92.5% | 77.5% |
| Choices-v2 test (60, short option labels) | not run alone | 71.7% | 96.7% |

| Public sample | Accuracy | Balanced | Wrong accepts at 0.9 |
| --- | ---: | ---: | ---: |
| SMS Spam | 98.8% | 98.2% | 1 of 72 |
| Rotten Tomatoes | 90.2% | 90.5% | 0 of 184 |
| TweetEval offensive | 82.2% | 78.7% | 17 of 76 |

**Choosing among options is fixed, but it fails the bar** on the original test (2 more mistakes of 52) and the email test (3 more of 40, all "yes" to texts that hold no email address). Offensive tweets get 17 confident wrong yeses, against 9 for 0.4.1.

**Why results swing from run to run.** In human-v8-1, v9-1 and v10-1 alike, the kept model is pass 1 of 3: `pipeline.py` keeps the pass with the lowest validation log loss, and that rises after pass 1 (v9-1: 0.182, 0.233, 0.283) while validation accuracy did not fall in v9-1 (92.6%, 93.1%, 93.6%). Rising log loss with steady accuracy usually means over-confidence, which the temperature fitted afterwards would correct, but the choice is made before that correction. So every run ships a model that has seen the data once, and small changes in the data move single tests by 5 to 15 points. Not yet shown: that a later pass, corrected, is better.

Next: choose the pass by log loss after fitting a temperature on the calibration split, and score every data mix with at least two seeds before calling a difference real. Then, for movie reviews, human-labeled sentiment data (the human mix has none) that shares nothing with Rotten Tomatoes. Models not downloaded (both fail); test files and logs in `runs/human-v9-1/results/` and `runs/human-v10-1/results/` on the agent machine (not in git). Colab session deleted.

## human-v11 (the human-v10-1 mix, new rule for keeping a pass, two seeds), 2026-12-23

`training/pipeline.py` now fits the temperature on the calibration split after every pass and keeps the pass with the lowest corrected validation log loss; `retrain.py --seed` sets the luck of the order. Same data and command as human-v10-1, commit `4f2ab96`, both seeds side by side on one A100 40 GB (39 GB used), 26 minutes of training.

**The first pass is no longer kept, and it should not have been.** Raw log loss still picks pass 1 for seed 42 (0.220, 0.239, 0.273), but corrected it is 0.197, 0.189, 0.195 (pass 2 kept). Seed 43: raw 0.235, 0.306, 0.305 (pass 1), corrected 0.231, 0.215, 0.199 (pass 3 kept), with validation accuracy up from 90.8% to 93.9%.

| Held-out test | 0.4.1 | human-v10-1 | v11, seed 42 | v11, seed 43 |
| --- | ---: | ---: | ---: | ---: |
| New test (480) | 90.6% | 90.6% | 89.4% | 91.0% |
| Fresh test (80) | 92.5% | 93.8% | 93.8% | 92.5% |
| Original test (52) | 94.2% | 90.4% | 96.2% | 98.1% |
| Choice test (20) | 90.0% | 95.0% | 100.0% | 95.0% |
| Spam test (32) | 93.8% | 93.8% | 90.6% | 96.9% |
| Email test (40) | 85.0% | 77.5% | 85.0% | 90.0% |
| Choices-v2 test (60) | not run alone | 96.7% | 96.7% | 95.0% |

| Public sample | Accuracy 0.4.1 / s42 / s43 | Balanced 0.4.1 / s42 / s43 | Wrong accepts at 0.9, 0.4.1 / s42 / s43 |
| --- | --- | --- | --- |
| SMS Spam | 95.8% / 97.0% / 98.4% | 97.0% / 98.2% / 97.9% | 5 of 77 / 0 of 72 / 1 of 71 |
| Rotten Tomatoes | 91.2% / 89.6% / 88.2% | 91.4% / 89.7% / 87.9% | 5 of 204 / 3 of 152 / 18 of 244 |
| TweetEval offensive | 79.4% / 82.8% / 82.4% | 67.9% / 77.5% / 79.9% | 9 of 44 / 9 of 53 / 31 of 110 |

**Seed 43 is the first human run to hold every synthetic test** (none below 0.4.1), but it fails the plan's public checks: movie reviews 3 points worse and far more confident wrong yeses (18 and 31, against 5 and 9). Seed 42 misses the new test by 0.2 of a point more than allowed and the spam test by one case. So the same data swings by up to 6 points on the small tests from luck alone, and movie reviews are worse in both.

## human-v12 (human-v11 plus 600 human-labeled review sentences, two seeds), 2026-12-23

Same command plus `--add data/reviews-v1.jsonl` ([reviews-v1](../data/reviews-v1.md)), same A100 session, seeds 42 (pass 1 kept) and 43 (pass 2 kept).

| Held-out test | 0.4.1 | v11, s42 / s43 | v12, s42 / s43 |
| --- | ---: | ---: | ---: |
| New test (480) | 90.6% | 89.4% / 91.0% | 91.9% / 90.4% |
| Fresh test (80) | 92.5% | 93.8% / 92.5% | 92.5% / 91.2% |
| Original test (52) | 94.2% | 96.2% / 98.1% | 96.2% / 96.2% |
| Choice test (20) | 90.0% | 100.0% / 95.0% | 95.0% / 100.0% |
| Spam test (32) | 93.8% | 90.6% / 96.9% | 84.4% / 90.6% |
| Email test (40) | 85.0% | 85.0% / 90.0% | 80.0% / 82.5% |
| Choices-v2 test (60) | not run alone | 96.7% / 95.0% | 90.0% / 95.0% |

| Public sample | Accuracy 0.4.1 | v11 | v12 | Wrong accepts at 0.9: 0.4.1, v11, v12 |
| --- | ---: | ---: | ---: | --- |
| SMS Spam | 95.8% | 97.0 / 98.4 | 97.2 / 94.2 | 5; 0 and 1; 0 and 11 |
| Rotten Tomatoes | 91.2% | 89.6 / 88.2 | 89.6 / 90.8 | 5; 3 and 18; 14 and 9 |
| TweetEval offensive | 79.4% | 82.8 / 82.4 | 79.2 / 81.6 | 9; 9 and 31; 39 and 32 |

**Both seeds fail, and the review sentences are not the cure.** Movie reviews average 90.2% against 88.9% for v11, a gain smaller than the gap between seeds and still below 0.4.1; the spam and email tests are lower in both seeds, and confident wrong yeses did not fall.

**What four runs say together.** Choosing among options is solved in this mix (95% or more on the choice test in all four). Accuracy on tweets is as good or better than 0.4.1 in all but one run. What keeps failing is the 0.9 gate: the new models accept many more tweets and reviews (up to 126 tweets against 44), and more of them wrongly. Not yet known: whether they are worse at the same number of accepted cases, or only surer of themselves, which a stricter gate would settle.

Next, before any more data: (1) save every public-sample probability and compare wrong accepts at equal coverage; (2) average the weights of the two seeds, a standard way to cancel luck, and score that. Models not downloaded; test files in `runs/human-v11-1`, `-2`, `human-v12-1` and `-2` on the agent machine (not in git; 1 is seed 42, 2 is seed 43). Colab session deleted.

## human-v13 (human-v11 again, on an L4), 2026-12-24

The plan was to train human-v11's two seeds again, average their weights, and compare all four at equal coverage. **The averaging did not happen:** a command meant to download seed 42's model ran the notebook's old first cell again, which begins by deleting the project folder. Seed 42's model and files were lost; its numbers below had already been printed. Seed 43 was still training and was saved by giving it its folders back. Same data and command as human-v11, commit `21010c5`.

| Held-out test | 0.4.1 | Seed 42 | Seed 43 |
| --- | ---: | ---: | ---: |
| New test (480) | 90.6% | 89.4% | 90.4% |
| Fresh test (80) | 92.5% | 96.2% | 96.2% |
| Original test (52) | 94.2% | 96.2% | 96.2% |
| Choice test (20) | 90.0% | 100.0% | 95.0% |
| Spam test (32) | 93.8% | 93.8% | 93.8% |
| Email test (40) | 85.0% | 85.0% | 87.5% |

0.4.1 was scored again in the same way on the same GPU; that differs by a few cases from the numbers above.

| Public sample (500 each) | Accuracy 0.4.1 / s42 / s43 | Wrong yeses at 0.9 of all accepted, 0.4.1 / s42 / s43 |
| --- | --- | --- |
| SMS Spam | 95.4% / 98.8% / 99.0% | 6 of 78 / 1 of 69 / 0 of 66 |
| Rotten Tomatoes | 91.4% / 89.4% / 89.0% | 4 of 202 / 2 of 201 / 1 of 175 |
| TweetEval offensive | 78.8% / 83.6% / 83.4% | 8 of 41 / 3 of 41 / 8 of 52 |

**Both seeds beat 0.4.1 on spam and tweets, and both miss the bar on movie reviews.** Seed 43 is the first run with no other failure: it holds all six of our own tests and has no more confident wrong yeses on any public sample. Text by text against 0.4.1 it gained 19 and lost 1 on spam (p < 0.001), gained 40 and lost 17 on tweets (p = 0.003), and gained 10 and lost 22 on movie reviews (p = 0.05).

**Seed 42**, in the same comparison: It gained 17 and lost none on spam (p < 0.001), gained 40 and lost 16 on tweets (p = 0.002), and gained 8 and lost 18 on movie reviews (p = 0.08). It made fewer confident wrong yeses on all three. It fails on the new test by one case (1.2 points down, 1 allowed) and on movie reviews.

**Equal coverage settles yesterday's question: these models order tweets better, they are not only surer or less sure of themselves.** Taking each model's surest yeses, as many as 0.4.1 accepts at 0.9:

| Sample | How many | Wrong, 0.4.1 / s42 / s43 | Ordering (AUC), 0.4.1 / s42 / s43 |
| --- | ---: | --- | --- |
| SMS Spam | 78 | 6 / 6 / 6 | 0.998 / 0.998 / 0.997 |
| Rotten Tomatoes | 202 | 4 / 2 / 3 | 0.971 / 0.962 / 0.963 |
| TweetEval offensive | 41 | 8 / 3 / 4 | 0.862 / 0.901 / 0.896 |

(AUC is the chance that a random yes text gets a higher probability than a random no text; 1 is perfect.) On spam the 78 surest cannot all be right, as only 74 are spam.

**Next:** train both seeds again (an A100 fits them side by side; an L4 takes them one after the other), copy each finished model aside at once, and average the weights. Movie reviews are the one thing left to win back: about 2 points in both seeds. Seed 43 kept pass 3 (corrected validation loss 0.208, 0.207, 0.175). Its last steps (compressing, tests) were run by hand after the folder was lost, with the same functions. Colab session deleted, no model downloaded.

## human-v14 (human-v13's two seeds again, and their average), 2026-12-25

Same data and command as human-v13, commit `0dccf8d`, Colab L4. Both seeds gave exactly yesterday's numbers on all six of our tests, so a run can be repeated from its seed and nothing is lost when a model is not kept. Then `retrain.py --average`: the plain mean of the two seeds' weights, compressed, calibrated and scored like any other run.

| Held-out test | 0.4.1 | Seed 42 | Seed 43 | Average |
| --- | ---: | ---: | ---: | ---: |
| New test (480) | 90.6% | 89.4% | 90.4% | 90.2% |
| Fresh test (80) | 92.5% | 96.2% | 96.2% | 95.0% |
| Original test (52) | 94.2% | 96.2% | 96.2% | 98.1% |
| Choice test (20) | 90.0% | 100.0% | 95.0% | 100.0% |
| Spam test (32) | 93.8% | 93.8% | 93.8% | 96.9% |
| Email test (40) | 85.0% | 85.0% | 87.5% | 85.0% |

Public samples (500 each), the average against the released 0.4.1 library's answers of [2026-12-17](public-benchmarks-v4.1.md), text by text:

| Sample | 0.4.1 | Average | Gained / lost | p | Wrong yeses at 0.9, average |
| --- | ---: | ---: | --- | ---: | --- |
| SMS Spam | 95.8% | 99.0% | 17 / 1 | < 0.001 | 0 of 67 |
| Rotten Tomatoes | 91.2% | 89.8% | 9 / 16 | 0.23 | 2 of 193 |
| TweetEval offensive | 79.4% | 83.2% | 40 / 21 | 0.02 | 8 of 54 |

At equal coverage (as many surest yeses as 0.4.1 accepts at 0.9), wrong ones 0.4.1 / average: spam 5 / 5 of 77, reviews 5 / 3 of 204, tweets 9 / 4 of 44. Ordering (AUC): 0.998 / 0.998, 0.971 / 0.964, 0.861 / 0.903. It chose right in 58 of 60 cases of the choices-v2 test.

**The best model so far, and it still misses the bar, by movie reviews alone.** It holds all six of our own tests, where only seed 43 did before. On reviews it is better than either seed (89.4% and 89.0%) and now within luck of 0.4.1, but the rule was written as "not worse", and it is 1.4 points lower. Not released. The same rule is met on confident answers: fewer wrong yeses on reviews than 0.4.1.

**Next:** the same recipe plus the contract questions (`--max-tokens 512 --add data/contracts-v1-train.jsonl --gradient-checkpointing`), two seeds and their average, scored on everything here and on the [160 contract questions](longer-input.md). If reviews are still the only miss, score all 1,066 Rotten Tomatoes test texts instead of 500 before deciding. AG News and TREC, which the bar also names, were not scored. The model was kept after all: the browser download, thought not to have started, arrived later (`runs/human-v14-avg/` on the agent's machine). Colab session deleted.

## human-v15 (contract questions, 512 tokens; two seeds and their average), 2026-12-26

Tests whether contract questions and room for longer texts help without costing anything elsewhere. Same data as human-v14 plus `--add data/contracts-v1-train.jsonl` ([contracts-v1](../data/contracts-v1.md), 1,264 training rows), `--max-tokens 512 --gradient-checkpointing`, commit `3c5ce16`, seeds 42 and 43 side by side on one Colab A100 (22 of 40 GB used). A pass took 33 minutes, so both were stopped after pass 2 of the 3 planned; the kept passes are 1 (seed 42, corrected validation loss 0.182, then 0.210) and 2 (seed 43, 0.206, then 0.198). Only the average was scored.

| Held-out test | 0.4.1 | v14 average | v15 average | Yeses at 0.9, wrong: 0.4.1 / v15 |
| --- | ---: | ---: | ---: | --- |
| New test (480) | 90.6% | 90.2% | 92.3% | 2 of 161 / 1 of 164 |
| Fresh test (80) | 92.5% | 95.0% | 93.8% | 0 of 30 / 0 of 30 |
| Original test (52) | 94.2% | 98.1% | 94.2% | 0 of 17 / 0 of 16 |
| Choice test (20) | 90.0% | 100.0% | 100.0% | |
| Spam test (32) | 93.8% | 96.9% | 96.9% | 0 of 15 / 0 of 10 |
| Email test (40) | 85.0% | 85.0% | 87.5% | 0 of 15 / 0 of 13 |

New test, item by item: 16 gained, 8 lost (p = 0.15). Log loss 0.4.1 / v15: New 0.213 / 0.206, Email 0.344 / 0.253, but slightly worse on three small tests: Fresh 0.170 / 0.185, Original 0.164 / 0.179, Spam 0.142 / 0.162.

| Public sample | 0.4.1 | v15 | Gained / lost | p | Yeses at 0.9, wrong: 0.4.1 / v15 |
| --- | ---: | ---: | --- | ---: | --- |
| SMS Spam (500) | 95.8% | 98.8% | 16 / 1 | < 0.001 | 5 of 77 / 0 of 69 |
| TweetEval offensive (500) | 79.4% | 82.0% | 27 / 14 | 0.06 | 9 of 44 / 11 of 56 |
| Rotten Tomatoes (500) | 91.2% | 89.8% | 11 / 18 | 0.27 | 5 of 204 / 3 of 210 |
| Rotten Tomatoes, all 1,066 | 91.5% | 90.3% | 18 / 30 | 0.11 | 18 of 431 / 17 of 437 |
| AG News, 4 options (300) | 92.0% | 92.0% | | | |
| TREC, 6 options (300) | 68.3% | 67.0% | | | |

0.4.1's numbers are the released library's answers of [2026-12-17](public-benchmarks-v4.1.md), except the 1,066 reviews, scored today the same way as v15 (`inspect_run.py --whole`).

| 160 contract questions | 0.4.1 | v15 | Yeses at 0.9, wrong: 0.4.1 / v15 |
| --- | ---: | ---: | --- |
| Short piece | 75.0% | 91.9% | 3 of 28 / 2 of 59 |
| Long piece (432 tokens on average) | 69.4% | 91.2% | 2 of 11 / 2 of 60 |

**Contracts went from a weak spot to about as good as the rest, and length no longer costs anything** (3 right only when short, 2 only when long). Read it with care: the contracts are new to the model, but the kinds of question are the ones it trained on ([longer-input.md](longer-input.md)).

**It still misses the bar, again by movie reviews alone, or nearly.** On all 1,066 reviews it is 1.2 points lower. That could still be luck (p = 0.11), and its confident answers are no worse, but the rule says "not worse". TREC is 4 questions lower out of 300, too few to tell. Not released.

**Next, a decision:** either release it and say openly that movie reviews lost about a point (everything else held or gained, contracts by 17 to 22 points), or win reviews back first. More review records did not help in human-v12. Not tried: a third seed in the average, which only takes time.

Kept on the owner's Google Drive, `My Drive/DecisionGator/checkpoints/human-v15-avg/` (the two large files are no longer on the agent's machine): the compressed model, its answers, and the unshrunk weights that DecisionBench needs (`v15-avg.safetensors`).

**2026-12-27: out as a preview, not a release** (deleted on 2026-12-29). The compressed model was on the branch `preview-0.5` of our Hugging Face page as `decisiongator-0.5.0-preview1`, with its own card; the rule above still stands for the release. Its manifest named MiniLM as the base model, because averaging dropped the training record; the preview's is corrected and `retrain.py --average` now carries it over. In the released 0.4.1 Linux library (`code/contracts_test.py`, stopped after 4 minutes) 49 contract answers came out as on the GPU but for one borderline case (0.68 against 0.32, over the 0.25 a release allows); median difference 0.002; 44 of 49 right. Before a release the same check must cover all platforms.

**2026-12-28: not released.** MarkMan said yes to 0.5 on condition that we could say why training on Measuring Hate Speech is allowed. 540 of human-v15's human training records come from it, and we could not ([the terms](../specs/open-training.md#measuring-hate-speech-left-out-2026-12-28)). Next is human-v16: the same recipe with [human-v16.jsonl](../data/human-v16.md), which leaves that set out. Not trained yet.

## human-v16 (human-v15 without Measuring Hate Speech; two seeds and their average), 2026-12-29

Tests whether the set we could not clear can be left out without loss. The human-v15 recipe with [human-v16.jsonl](../data/human-v16.md), seeds 42 and 43 side by side on a Colab A100 (30 minutes a pass), both stopped after pass 2 of 3; pass 2 was the better one for both (corrected validation loss 0.193 and 0.198). Only the average was scored. 0.4.1's review and contract answers were scored again today in the same way.

| Held-out test | 0.4.1 | v15 | v16 | Yeses at 0.9, wrong: 0.4.1 / v16 |
| --- | ---: | ---: | ---: | --- |
| New test (480) | 90.6% | 92.3% | 91.2% | 2 of 161 / 5 of 188 |
| Fresh test (80) | 92.5% | 93.8% | 93.8% | 0 of 30 / 0 of 31 |
| Original test (52) | 94.2% | 94.2% | 98.1% | 0 of 17 / 0 of 19 |
| Choice test (20) | 90.0% | 100.0% | 100.0% | |
| Spam test (32) | 93.8% | 96.9% | 96.9% | 0 of 15 / 0 of 12 |
| Email test (40) | 85.0% | 87.5% | 85.0% | 0 of 15 / 0 of 15 |

| Public sample | 0.4.1 | v15 | v16 | Gained / lost | p | Yeses at 0.9, wrong: 0.4.1 / v16 |
| --- | ---: | ---: | ---: | --- | ---: | --- |
| SMS Spam (500) | 95.8% | 98.8% | 98.6% | 15 / 1 | < 0.001 | 5 of 77 / 1 of 71 |
| TweetEval offensive (500) | 79.4% | 82.0% | 83.8% | 45 / 23 | 0.01 | 9 of 44 / 25 of 105 |
| Rotten Tomatoes, all 1,066 | 91.4% | 90.3% | 91.2% | 19 / 21 | 0.87 | 17 of 430 / 16 of 429 |
| AG News, 4 options (300) | 92.0% | 92.0% | 91.3% | | | |
| TREC, 6 options (300) | 68.3% | 67.0% | 71.7% | | | |

| 160 contract questions | 0.4.1 | v15 | v16 | Yeses at 0.9, wrong: 0.4.1 / v16 |
| --- | ---: | ---: | ---: | --- |
| Short piece | 75.0% | 91.9% | 91.2% | 3 of 28 / 2 of 68 |
| Long piece (432 tokens on average) | 69.4% | 91.2% | 90.6% | 2 of 11 / 5 of 68 |

**Leaving the set out cost nothing we can measure, and movie reviews came back:** 2 fewer right out of 1,066, which is chance.

**What is worse than 0.4.1, and against the letter of our rule:**

- It is sure more often, and some of that sureness is wrong. Offensive tweets: 25 wrong of 105 yeses at 0.9 (24%), against 9 of 44 (20%). New test: 5 of 188, against 2 of 161. It is the cutoff that moved, not the judgment: among as many of its surest yeses as 0.4.1 gave, it is wrong less often (4 against 9 on tweets, 1 against 2 on the New test).
- Log loss is worse on movie reviews (0.264 against 0.233) and the Fresh test (0.183 against 0.170); better on the other six yes/no tests.
- AG News: about 2 fewer right out of 300.

**The three platforms agree** (`model-parity.yml`, the released 0.4.1 native library with this model, 121 questions, Linux as the reference): largest difference 0.11 on Mac, 0.09 on a second Linux machine, 0 on Windows; at most 1 decision changed. A release allows 0.25 and 5%.

**State:** released as version 0.5.0 on 2026-12-29, as an exception to our own bar ([why](../specs/model-and-training.md#the-bar-for-a-release)). The native files are 0.4.1's, unchanged; the contract answers are in [longer-input-contracts-v16.json](longer-input-contracts-v16.json). The answers to the held-out tests are in [human-v16/](human-v16/).
