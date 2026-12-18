# Retraining on public human-labeled data: run results

Working report for [the plan](../specs/retraining-human-data.md); it goes into the release report when a model ships, or is deleted with the plan.

Each run: `training/retrain.py --no-corrections --skip-baseline --epochs 3 --human data/human-v5.jsonl --human-ratio R`, on Google Colab (NVIDIA A100-SXM4-40GB), from commit `99ad878`. Scores are the held-out synthetic tests that `retrain.py` prints, on the compressed bundle; the public human-labeled samples are not scored yet.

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
