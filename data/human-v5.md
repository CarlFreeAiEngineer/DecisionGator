# human-v5: training records from public, human-labeled datasets

`human-v5.jsonl` is built by `build_human.py` for the 0.5 retraining ([plan](../specs/model-and-training.md)). It holds 10,895 records (10.3 MB): 9,996 yes/no records and 899 choose records, which the pipeline expands to 6,342 yes/no rows (one per option). Same record format as `plain-questions.jsonl` and `choices-v2.jsonl`, plus `source` (the dataset), `license` and `source_row` (the row's own id in that dataset). `review_status` is `human_labeled_public`; `provenance` names the dataset page and pinned revision. Splits are 80/10/10 train/validation/calibration by group, with a yes and its paired no always in the same split (the counts per split are printed by the build). 4 YouTube spam pairs are dropped because, with their question, they exceed the model's 256-token input limit.

**Since 2026-12-29 the 2,000 Measuring Hate Speech records have no text** (`content` is null) here and in human-v6 and human-v7, because we could not show that we may pass those comments on. Ids, labels and `source_row` stay. The build below brings the text back; run `strip_comment_text.py` before committing. A model can only be trained on the rebuilt files.

Rebuild (never plain `uv run` inside the repo, it pulls the training stack):

    uv run --no-project --script data/build_human.py --data /tmp/dg-human-data

Every file is downloaded from an exact revision URL and checked against a sha256 written in the script; a mismatch stops the build. Sampling uses fixed seeds (base seed 20261218). Rebuilding and then taking the text out gives an identical file. None of the eight datasets was left out: all downloaded and all licenses matched the plan.

## Datasets, licenses, counts

| Dataset | License | Records | Used for |
|---|---|---:|---|
| [Civil Comments](https://huggingface.co/datasets/google/civil_comments) | CC0-1.0 | 2,000 | toxic yes/no |
| [Measuring Hate Speech](https://huggingface.co/datasets/ucberkeley-dlab/measuring-hate-speech) | CC BY 4.0 | 2,000 | insult and hate speech yes/no (1,000 each) |
| [YouTube Spam Collection](https://archive.ics.uci.edu/dataset/380/youtube+spam+collection) | CC BY 4.0 | 2,000 | spam yes/no |
| [PAWS-Wiki](https://huggingface.co/datasets/google-research-datasets/paws) | free for any purpose | 2,000 | same meaning yes/no |
| [WANLI](https://huggingface.co/datasets/alisawuffles/WANLI) | CC BY 4.0 | 2,000 | "does the text say X?" |
| [CLINC150](https://huggingface.co/datasets/clinc/clinc_oos) | CC BY 3.0 | 300 choose (~2,100 rows) | what the user wants, with "None of these" |
| [Banking77](https://huggingface.co/datasets/PolyAI/banking77) | CC BY 4.0 | 300 choose (~2,100 rows) | kind of banking request |
| [MASSIVE](https://github.com/alexa/massive) (en-US) | CC BY 4.0 | 299 choose (~2,100 rows) | what the user wants the assistant to do |

Yes/no totals are exactly 5,000 yes and 5,000 no. Where the license is not CC0, attribution is required and is met by this table, the per-record `source`, `license` and `provenance`, and these credits:

- Civil Comments: Jigsaw / Conversation AI and Civil Comments, CC0 1.0 (<https://creativecommons.org/publicdomain/zero/1.0/>). Only the validation shard was used (97,320 comments), of which 62,270 passed the filters.
- Measuring Hate Speech: Kennedy, Bacon, Sahn and von Vacano, "Constructing interval variables via faceted Rasch measurement and multitask deep learning: a hate speech application", 2020, UC Berkeley D-Lab, CC BY 4.0 (<https://creativecommons.org/licenses/by/4.0/>). The comments were collected from Reddit, Twitter and YouTube by the dataset authors; the CC BY 4.0 license is theirs, and the platforms' own terms were reviewed on 2026-12-28, after which the set was left out of [human-v16](human-v16.md) ([why](../specs/open-training.md#measuring-hate-speech-left-out-2026-12-28)).
- YouTube Spam Collection: Alberto, Lochter and Almeida, "TubeSpam: Comment Spam Filtering on YouTube", 2015, UCI Machine Learning Repository, CC BY 4.0.
- PAWS-Wiki (labeled final, train): Zhang, Baldridge and He, "PAWS: Paraphrase Adversaries from Word Scrambling", NAACL 2019, Google LLC. Its card says it "may be freely used for any purpose", with acknowledgement of Google appreciated. The Hugging Face license tag reads "other".
- WANLI: Liu, Swayamdipta, Smith and Choi, "WANLI: Worker and AI Collaboration for Natural Language Inference Dataset Creation", 2022, CC BY 4.0.
- CLINC150 (the `plus` variant of oos-eval, train): Larson et al., "An Evaluation Dataset for Intent Classification and Out-of-Scope Prediction", EMNLP 2019, CC BY 3.0 (<https://creativecommons.org/licenses/by/3.0/>).
- Banking77: Casanueva et al., "Efficient Intent Detection with Dual Sentence Encoders", 2020, PolyAI, CC BY 4.0.
- MASSIVE (en-US, train): FitzGerald et al., "MASSIVE: A 1M-Example Multilingual Natural Language Understanding Dataset with 51 Typologically-Diverse Languages", 2022, Amazon, CC BY 4.0.

Each yes/no text is used for both questions of its pair (see below), so 1,000 texts give 2,000 records. WANLI is the exception: premises are almost all unique, so each record is one text with one question, half "yes" (entailment) and half "no" (neutral or contradiction: 500 each). Texts longer than 600 characters or shorter than 12 are skipped. Within one dataset, repeated texts are removed, and a text that appears with two different labels is removed.

## How labels were made

- Civil Comments: toxic is a score of 0.6 or more, not toxic is exactly 0. Scores in between are not used.
- Measuring Hate Speech (one row per annotator, collapsed to one per comment): insult is a mean insult rating (0 to 4) of 3 or more, not insult 0.5 or less; hate speech is the dataset's score above 0.5, not hate speech 0 or below.
- YouTube Spam Collection: its own spam / not spam class.
- PAWS-Wiki: its own paraphrase / not-paraphrase label. The text is `Sentence 1: ...` then `Sentence 2: ...`; the sentences keep the dataset's spaced punctuation.
- WANLI: `gold` entailment is yes; neutral and contradiction are no. Sentence-final periods of the hypothesis are removed inside the question.
- Choose records: 6 to 8 options (random per record), the right one always among them, order shuffled; about half the wrong options come from intents sharing the first word of the right one. Intent names have underscores turned into spaces. CLINC150 only: 30 records are out-of-scope texts and 20 more in-scope texts have their true intent removed; for these 50 the right answer is "None of these", which is always the last option. Texts are spread over intents (at most 3 per CLINC150 intent, 5 per Banking77 or MASSIVE intent).

## The questions

Fixed in constants at the top of `build_human.py`, written before anything was scored. Each pair is (question whose answer is yes for the positive class, question whose answer is yes for the other class), so every text gets one yes record and one no record.

| Dataset | Question 1 | Question 2 |
|---|---|---|
| Civil Comments | Is this comment toxic? | Is this comment civil and respectful? |
| MHS insult | Does this comment insult someone? | Is this comment free of insults? |
| MHS hate | Is this comment hate speech? | Is this comment free of hate speech? |
| YouTube spam | Is this comment spam? | Is this comment a normal reaction from a viewer, not an advertisement? |
| PAWS-Wiki | Do the two sentences mean the same thing? | Do the two sentences mean different things? |
| WANLI | Does the text say that "(hypothesis)"? | (none) |
| CLINC150 | What does the user want? | |
| Banking77 | Which kind of banking request is this? | |
| MASSIVE | What does the user want the assistant to do? | |

PAWS-Wiki is the only one with `criteria` (what counts as the same meaning: the same thing said in other words, versus a changed meaning such as swapped roles, even with nearly the same words). The other records have `criteria: null`.

## Overlap with the five held-out tests

A text is dropped when, after lower-casing and reducing to letters and digits, it equals a test text, or shares a run of 8 or more words with one. All parts of a record are checked (both PAWS sentences, the WANLI premise and hypothesis). The tests are the whole sets: SMS Spam (5,574), Rotten Tomatoes test (1,066), TweetEval offensive test (860), AG News test (7,600), TREC test (500), the same files as `code/public_benchmarks.py`. The check runs on every candidate before sampling, so the totals below are over all candidates, not just the chosen ones.

| Dataset | Candidates | Dropped, whole text | Dropped, 8-word run | Matched test sets |
|---|---:|---:|---:|---|
| Civil Comments | 73,828 | 1 | 5 | AG News 2, Rotten Tomatoes 3, SMS 1 |
| MHS insult | 24,106 | 1 | 4 | SMS 3, AG News 1, TweetEval 1 |
| MHS hate | 35,688 | 1 | 4 | SMS 3, AG News 1, TweetEval 1 |
| YouTube spam | 1,956 | 1 | 0 | SMS 1 |
| PAWS-Wiki | 49,401 | 0 | 0 | none |
| WANLI | 102,885 | 0 | 25 | AG News 15, TweetEval 4, Rotten Tomatoes 2, TREC 2, SMS 2 |
| CLINC150 | 15,250 | 0 | 0 | none |
| Banking77 | 10,003 | 0 | 0 | none |
| MASSIVE | 11,514 | 1 | 0 | TREC 1 |

In all, 43 candidate texts were dropped (MHS counts its comments once per question, so its 10 distinct hits show up twice). No text from any held-out test remains in `human-v5.jsonl` by this check. The check does not catch paraphrases or shared runs shorter than 8 words, and it does not look at the 0.4.1 benchmark samples separately because the whole sets are covered.

## Notes

- This file has not been scored or trained on.
- Nothing from the AG News corpus, SST-2, TweetEval or SemEval tasks was used.
- Skipped for length: Civil Comments 11,288 (long comments), WANLI 321, MASSIVE 381, CLINC150 185, YouTube 152, others fewer. Candidates removed as repeats: 1,000 or fewer per dataset (YouTube 217, Civil Comments 261).
