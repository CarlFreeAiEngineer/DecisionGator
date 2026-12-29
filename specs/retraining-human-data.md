# Plan: retraining on public, human-labeled data (version 0.5)

Delete this page when a model trained this way is released or dropped; move what is still true into [model-and-training.md](model-and-training.md) and [open-training.md](open-training.md).

Why: 0.4.1 was trained and tested only on machine-written text. On public human-labeled data it scored SMS spam 95.8%, movie reviews 91.2%, offensive tweets 79.4%, and up to 1 in 5 of its confident yeses were wrong ([report](../reports/public-benchmarks-v4.1.md)). The owner said yes to making this the next product work on 2026-12-17 (request 14). Research done 2026-12-18; licenses checked on each dataset's own page that day.

## Training data

First run, licenses that allow commercial use and passing the text on (the project publishes its training data and ships weights under Apache-2.0):

| Dataset | License | Size | In base model's training | Use |
|---|---|---:|---|---|
| Civil Comments (Jigsaw) | CC0-1.0 | ~1.8M | no | toxic yes/no |
| Measuring Hate Speech (Berkeley), left out since 2026-12-28 | CC BY 4.0 | 39.5k | no | insult, hate yes/no |
| YouTube Spam Collection (UCI 380) | CC BY 4.0 | 1,956 | no | spam yes/no |
| CLINC150 (oos-eval) | CC BY 3.0 | 23.7k | no | choose, with "none of these" |
| Banking77 | CC BY 4.0 | 13k | yes | choose |
| MASSIVE (en-US) | CC BY 4.0 | 16.5k | yes | choose |
| PAWS-Wiki | free for any purpose | 65k | no | same meaning yes/no |
| WANLI | CC BY 4.0 | 108k | yes | "does the text say X?" |

Held for later: BoolQ and DBpedia-14 (share-alike licenses, which might bind the weights), Davidson, HateXplain and GoEmotions (tweets and Reddit comments, whose platform terms may limit republishing the text).

## Measuring Hate Speech, left out (2026-12-28)

MarkMan's yes to releasing human-v15 as 0.5 (request 35) had a condition: say why training on this set is allowed, or do not release. **human-v15 was trained on it (540 of its human training records), and we could not show that it is allowed, so human-v15 is not released.** This is a reading of the terms, not legal advice.

- **The dataset:** its card gives CC BY 4.0 and says nothing about the platforms' terms or the comment writers' rights. The authors can license their labels; nothing we found shows that they could license other people's comments.
- **X (Twitter)**, [developer policy](https://docs.x.com/developer-terms/policy), read that day: whoever passes X content to third parties "may only distribute Post IDs, Direct Message IDs, and/or User IDs", with narrow exceptions. The dataset, and our `data/human-v5.jsonl` to `human-v7.jsonl`, hold the text itself.
- **Reddit**, [Data API terms](https://redditinc.com/policies/data-api-terms), last revised 2026-07-20: no right is given to use User Content "for training a machine learning or AI model, without the express permission of rightsholders".
- **YouTube**, [developer policies](https://developers.google.com/youtube/terms/developer-policies): we found nothing about training, but limits on storing API data and passing it on.
- **The other side:** these terms bind those who take data from the platforms, the set was collected years before today's wording, and we agreed to none of them. That makes trouble unlikely. It does not make a "yes, allowed" we can write in a release report.

**Not solved by leaving it out:** the base model, also under the released 0.4.1, was itself trained on tweets and social media posts, by its author's [list for the v1 models](https://github.com/MoritzLaurer/zeroshot-classifier/blob/7f82e4ab88d7aa82a4776f161b368cc9fa778001/v1_human_data/datasets_overview.csv) (`hate_speech_offensive`, `hatexplain`, `social_bias_frames`). The next release report says so.

**Still public, to be decided with the next request:** the `preview-0.5` branch on Hugging Face (human-v15 itself; its card names the dataset) and the comments' text in `data/human-v5.jsonl`, `human-v6.jsonl` and `human-v7.jsonl` on GitHub.

**Next run, human-v16:** human-v15's recipe with [human-v16](../data/human-v16.md) (`--check-only` passed). Start it first thing in a run, both seeds side by side on an A100, stop both after pass 2 as human-v15 was, then average:

```
uv run training/retrain.py --name human-v16-1 --seed 42 --no-corrections --skip-baseline --epochs 3 --max-tokens 512 --gradient-checkpointing --human data/human-v16.jsonl --human-ratio 1 --add data/policy-pairs-v1.jsonl --add data/hard-negatives-v1.jsonl --add data/choices-v2.jsonl --add data/contracts-v1-train.jsonl
```

The second is `--name human-v16-2 --seed 43`; the average is the same data arguments with `--name human-v16-avg --average runs/human-v16-1 runs/human-v16-2`. Score everything in human-v15's three tables, all 1,066 reviews included. Offensive tweets are the most likely to suffer. Then ask MarkMan again, with the numbers.

## Keeping the tests clean

The five public test sets stay out of training: SMS Spam, Rotten Tomatoes, TweetEval offensive, AG News, TREC. So also no SST-2 (same snippets as Rotten Tomatoes), no TweetEval or SemEval-2019 task, nothing drawn from the AG News corpus. Every training text that matches a test text, whole or in long shared runs of words after normalizing, is removed. Questions are written before anything is scored, the benchmarks are scored once at the end, on new 500-case samples drawn with a new seed (the old samples kept for comparison).

## Turning rows into questions

- Yes/no: one fixed plain question per dataset, asked in pairs (for each text, one question whose answer is yes and one whose answer is no), so the model must read the question, as in `data/plain-questions.jsonl`. Where a dataset has its own rule (any profanity counts as offensive), say it in `criteria`.
- Choose: 6 to 8 options per example, the right one always among them (the pipeline makes one row per option, so all 77 Banking77 intents would cost 77 rows).
- Mix: at most about 2,000 rows per dataset, 15,000 to 20,000 human rows in all, with the 3,458 synthetic records repeated to stay 30 to 40% of rows. Try 1:1, 1:3 and 1:5 synthetic to human; 0.4.1's recipe otherwise, 3 epochs instead of 5.

## Compute and cost

0.4.0 trained on a Colab A100 at about 90 seconds an epoch on 3,700 rows; a whole `training/retrain.py` run is about half an hour on a 40 GB A100 (`colab/retrain.ipynb`). At about 20,000 rows: about an hour a run, 5 to 6 A100 hours for the three mixes plus two repeat seeds. Estimate $7 to $10 of Colab units, or $10 to $20 rented; budget $25, which needs the owner's yes before it is spent.

## When it ships

Only if all hold, on the compressed bundle as released, not just the training checkpoint:

- No drop of more than 1 point on any held-out test in `retrain.py` (New test 480, Fresh, Original, Choice, Spam, Email), checked case by case (McNemar's test).
- Probabilities no worse (log loss, calibration error), and no more wrong accepts at the 0.9 gate on those tests.
- On the new samples: TweetEval offensive balanced accuracy clearly better, the other two not worse, wrong accepts at 0.9 lower on all three; AG News and TREC not worse.

## Steps

1. Done 2026-12-18: `data/build_human.py` downloads pinned versions and writes `data/human-v5.jsonl` (10,895 records after dropping 4 pairs too long for the 256-token limit, about 16,300 rows once choose records are expanded; 43 texts dropped for overlap with the five tests); details and open points in [human-v5.md](../data/human-v5.md). Measuring Hate Speech is out since 2026-12-28 (below). Add rhetorical-question and call-style lines (see `code/call_questions.py`).
2. Questions written and committed before any scoring.
3. Training runs on Colab (the owner's yes for the money first): `uv run training/retrain.py --no-corrections --epochs 3 --human data/human-v5.jsonl --human-ratio R --name human-R` for R = 1, 3 and 0 (0 keeps all: 12,905 human training rows beside 3,674 synthetic, about 3.5 to 1). `--check-only` checks the mix without training (passed for all three on 2026-12-18).
   Timing and saving (2026-12-26): two seeds side by side at 512 tokens with `--gradient-checkpointing` took 33 minutes a pass on an A100, and averaging plus every test 21 minutes more, so three passes do not fit a two-hour run. If time is short, stop the trainers after a finished pass: `--average` needs only each run's `checkpoint/best`. To bring files home, call `google.colab.files.download` for all of them in one cell, click Allow when Chromium asks about several files (it waits silently, and only a screenshot shows it), and do not run that cell again until they have arrived, which cancels them.

   How an agent runs it from the VM (2026-12-21): open `colab.research.google.com/github/CarlFreeAiEngineer/DecisionGator/blob/main/colab/retrain.ipynb` in the desktop's Chromium (Google signed in with the stored password; it is often signed out in the morning), set the cells' text through the page's `monaco.editor.getModels()` over the debugging port, then Ctrl+F9 and "Run anyway". The notebook asks for an A100, but when none is free Colab connects an L4 (24 GB) and from then on keeps L4 as the notebook's type: interrupt, set Runtime > Change runtime type back to A100 and Save, end the L4 session under Manage sessions ("Too many sessions" otherwise), then Run all again. On 2026-12-21 the second try got an A100 within a minute. On 2026-12-22 no A100 or G4 was free in three tries, and the L4 did the job: 19 GB used, about 8 minutes a pass (an A100 takes 5), so let the L4 run instead of trying again. A click on "Run all" starts it (Ctrl+F9 sent by a program did nothing that day), and Colab's Terminal button shows progress: `tail -c 700 train.log`. On 2026-12-23 an A100 came at once and two seeds ran side by side on it (39 of 40 GB, about 9 minutes a pass each), which is the way to do two seeds. A command goes into the Terminal as a `paste` event on its `.xterm-helper-textarea` plus Enter; typed keys do not arrive. Editing a cell that is already queued has no effect (the old text runs): press its run button again. Getting results out: print a base64 tar in a cell and read `.output` from the page. On 2026-12-24 only an L4 was free; two runs do not fit it together, not even one training while another is being tested (out of memory), so go strictly one after the other, about 30 minutes each with tests. **Never press a cell's run button, or Ctrl+Enter, while results sit in `/content/DecisionGator`:** the page may run the cell's old text, and the setup cell begins with `rm -rf DecisionGator`. That cost a finished model on 2026-12-24. Copy each finished run to another folder at once, and work from the Terminal. On 2026-12-25 Google was signed out: `desktopia --transport vnc://EmeraldVM-DecisionGator type-secret google/freeideas/password --element N` types the stored password (the local screen is not supported on Linux; check that the box is not empty, as the page can redraw and drop it), then press Next. Asking for an A100 gave a T4, which is too small: set Runtime > Change runtime type to L4 yourself, and end the T4 session under Manage sessions if Colab says "Too many sessions". One started script that trains, copies and scores everything in turn (both seeds, their average, 0.4.1) needs no further presses. Allow 95 minutes for that on an L4. Results came out as a base64 tar printed by a cell. To keep a model, upload it from the Terminal instead of `files.download`, which did not start.
   Easier since 2026-12-29: the relay. Start the `colabmcp` cell in the notebook once from the browser, then every command goes through `colabmcp run_shell '...'` with no page involved, and long jobs run as background jobs. Two traps: give each job that runs beside another its own `UV_PROJECT_ENVIRONMENT` (two `uv run` in one folder rebuild the same `.venv` under each other and break it), and do not stop jobs with `pkill -f NAME`, which also kills the shell that carries the command; use the process numbers. At the end `colabmcp down` gives the machine back; it waits until Colab has let go, about a minute (keep the notebook page open until then).
4. The checks above, a report in `reports/` (runs so far: [retrain-human-v5.md](../reports/retrain-human-v5.md); human-1, human-3, human-v6-1, which drops the YouTube spam records ([human-v6](../data/human-v6.md)), human-v7-1, which adds written rules ([human-v7](../data/human-v7.md)), and human-v8-1, which adds rule-flip pairs ([policy-pairs-v1](../data/policy-pairs-v1.md)) and so follows widening rules but over-calls spam on hard negatives, human-v9-1, which adds [hard negatives](../data/hard-negatives-v1.md) and fixes that, and human-v10-1, which adds [choices-v2](../data/choices-v2.md) and fixes choosing among options, and human-v11 and human-v12, two seeds each with the pass now chosen after the temperature, the second with [review sentences](../data/reviews-v1.md) added, all fail the bar; human-v13, the human-v11 mix again, has a seed that passes everything but movie reviews (89.0% against 91.4%); human-v14, the average of its two seeds (`retrain.py --average`), passes everything but movie reviews (89.8%); human-v15, the same with [contract questions](../data/contracts-v1.md) and a 512-token limit, lifts contracts from 75% to 92% and long pieces from 69% to 91%, and misses by movie reviews again (90.3% against 91.5% on all 1,066); not released, because of Measuring Hate Speech (above); human-v16, the same without it, keeps the contracts gain (91%) and gets movie reviews back (91.2% against 91.4%), and all three platforms agree, but it is sure more often and a little more often wrong when sure; MarkMan is asked; `training/inspect_run.py` prints the spam-test answers and scores a run on the public samples), then a release.

## Where the full-size checkpoints are

Training starts from these, and they are too large for GitHub. They are on the owner's Google Drive, in `My Drive/DecisionGator/`:

- `checkpoints/v4-large/`: 0.4.0 at full size, the starting point of 0.4.1 (its compressed form), 0.4.2 and 0.4.3. Copy it to `runs/v4-large/` to use the commands in the reports.
- `checkpoints/evidence-new-large/`: the large evidence checker, the teacher of `evidence-check-0.2`. Its ONNX form was deleted; export it again if needed.
- `checkpoints/human-v15-avg/`: the 0.5 preview at full size, with its scores.
- **Not there yet: human-v16-avg** (2026-12-29). It is on the web host outside the public folder, `ace@ordinarydata.com:DecisionGatorWeights/human-v16-avg/` (`weights/` full size, `model/` compressed, `res/` scores).
- `0.4.3/`: the guard model's checkpoint and its two unpublished wheels.

Put a new checkpoint there as soon as a run is worth keeping, and delete the local copy once it reads back from another computer. The two 0.4.2 candidates (`v4.2`, `v4.2-ft`) and the first large evidence checker were deleted on 2026-12-27; their scores are in `reports/`.
