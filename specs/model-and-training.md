# Model and training

## Starting approach

Fine-tune an existing language-understanding model. Training general language understanding from scratch is outside the initial project scope. A small output space reduces output work; it does not make understanding arbitrary questions trivial.

Start by comparing compact pretrained encoders that jointly read the content, question, and criteria and produce a binary classification score. A classification head is a small learned output layer that maps the model's representation to the decision. Prefer one forward evaluation without generated answer tokens.

The first size search should cover roughly 30–150 million total parameters, subject to available checkpoints and licenses. At one byte per parameter, 100 million parameters require roughly 100 MB for weights alone; runtime code, tokenizer, nonquantized tensors, and working memory are additional. These are planning estimates, not package sizes.

Use an existing natural language inference model as an initial baseline. Such models assess whether one text supports another. Their entailment, contradiction, and neutral scores are not automatically the required yes/no probability. In particular, dropping neutral and renormalizing the other two can turn lack of evidence into false certainty. Measure the baseline, then train the intended binary task explicitly.

Compare an instruction-aware classifier if an appropriate redistributable checkpoint is available. If compact encoders fail the unseen-question tests, compare a small decoder model with a classification head or constrained yes/no scoring. Account for the entire input-processing cost and calibrate its outputs too. Do not adopt a larger architecture until the smaller approach's failures are documented.

## Training environment

The inspected development device is an Apple M1 Pro with 32 GB unified memory. Start with PyTorch and its MPS backend for Apple GPU acceleration, after a small compatibility and memory test. Use CPU for unsupported operations only when explicitly recorded; silent fallback can hide severe performance problems.

Profile a short run before a full experiment: sequence length, batch size, peak memory, examples per second, and estimated total duration. Reduce batch size or use gradient accumulation when useful. Local fine-tuning is plausible at the proposed scale, not yet demonstrated.

Google Colab Pro is the fallback training environment. Record the actual allocated accelerator and memory; a subscription is not a guarantee of a particular GPU. Use the same versioned data, configuration, and checkpoint formats locally and in Colab. Save resumable checkpoints so a session ending does not discard the run.

Use `uv` for Python dependency management. A multi-file implementation gets `pyproject.toml` and a committed `uv.lock`; standalone scripts get PEP 723 dependency metadata and a `uv run --script` shebang. Pin model revisions and dependency versions. Record seeds, optimizer settings, preprocessing, hardware, and data hashes with each experiment.

## Data design

Each example records content, question, optional criteria, label, label provenance, source identifier, task family, and split. Keep uncertain or disputed annotations distinguishable from clear binary labels. Document whether any fractional target reflects annotator disagreement, observed frequency, or a teacher estimate; those meanings are not interchangeable.

Start with a small human-reviewed evaluation set across intent, textual evidence, policy conditions, and matching/duplicate judgments. Include positives, negatives, negation, quotations, mixed intent, implicit requests, absent evidence, contradictory evidence, numerical boundaries, and distracting instructions. Evaluate ordinary questions without criteria as well as questions with criteria.

Gather and license training data separately. Synthetic examples or a stronger local model may help enlarge it, but generated labels require quality checks and are not independent ground truth. Hosted teachers are optional research tools, not a runtime dependency or an assumed budget. Do not make copying Jev's outputs a prerequisite.

Split by source and task family before generating paraphrases or synthetic variations. Keep related documents, templates, and paraphrases in the same partition. Maintain separate training, model-selection validation, calibration, and final test sets. Include final tests with entire question families and source domains absent from training.

## Objective and calibration

Train the binary head with binary cross-entropy or an equivalent proper probabilistic loss. Use soft labels only when their meaning is justified. Track class balance and natural application prevalence; artificial balancing can change probability estimates even when classification accuracy improves.

Fit a simple calibration transform on a separate representative calibration partition. Temperature scaling is the starting candidate, not a guarantee. Evaluate calibration again after export and quantization, and fit the deployed model's transform without accessing the final test labels.

Choose architecture and training scale from measured accuracy, probability quality, memory, and latency. Do not prescribe reinforcement learning simply because Jev describes using it. Supervised learning and held-out calibration are the first experiment.

Passage reranking for retrieval-augmented generation was measured in [the reranking report](../reports/rag-rerank/README.md): ranking is competitive, but probabilities are too high for on-topic passages that do not answer. Any improvement there is planned as additional training data on the existing architecture; see that report's follow-up section.

## How 0.5.0 was trained

Two runs (seeds 42 and 43) on an A100, stopped after pass 2 of 3, then the plain average of their weights ([all numbers](../reports/retrain-human-v5.md)):

```
uv run training/retrain.py --name human-v16-1 --seed 42 --no-corrections --skip-baseline --epochs 3 --max-tokens 512 --gradient-checkpointing --human data/human-v16.jsonl --human-ratio 1 --add data/policy-pairs-v1.jsonl --add data/hard-negatives-v1.jsonl --add data/choices-v2.jsonl --add data/contracts-v1-train.jsonl
```

The second is `--name human-v16-2 --seed 43`; the average is the same data arguments with `--name human-v16-avg --average runs/human-v16-1 runs/human-v16-2`.

## The bar for a release

A newly trained model ships only if all hold, on the compressed bundle as released, not just the training checkpoint:

- No drop of more than 1 point on any held-out test in `retrain.py` (New test 480, Fresh, Original, Choice, Spam, Email), checked case by case (McNemar's test).
- Probabilities no worse (log loss, calibration error), and no more wrong accepts at the 0.9 gate on those tests.
- On the new samples: TweetEval offensive balanced accuracy clearly better, the other two not worse, wrong accepts at 0.9 lower on all three; AG News and TREC not worse.

**2026-12-29: 0.5.0 was released as an exception to this bar** (MarkMan's yes, request 38). It breaks the rule on wrong accepts at the 0.9 gate: offensive tweets 25 of 105 (0.4.1: 9 of 44), New test 5 of 188 (2 of 161); log loss is worse on movie reviews and the Fresh test. It was released because it is right more often (contracts 75% to 91%, spam 95.8% to 98.6%), and the release notes say near the top what got worse. The bar stands for the next release.

## Keeping the tests clean

The five public test sets stay out of training: SMS Spam, Rotten Tomatoes, TweetEval offensive, AG News, TREC. So also no SST-2 (same snippets as Rotten Tomatoes), no TweetEval or SemEval-2019 task, nothing drawn from the AG News corpus. Every training text that matches a test text, whole or in long shared runs of words after normalizing, is removed. Questions are written before anything is scored, the benchmarks are scored once at the end, on new 500-case samples drawn with a new seed (the old samples kept for comparison).

## Turning rows into questions

- Yes/no: one fixed plain question per dataset, asked in pairs (for each text, one question whose answer is yes and one whose answer is no), so the model must read the question, as in `data/plain-questions.jsonl`. Where a dataset has its own rule (any profanity counts as offensive), say it in `criteria`.
- Choose: 6 to 8 options per example, the right one always among them (the pipeline makes one row per option, so all 77 Banking77 intents would cost 77 rows).
- Mix: at most about 2,000 rows per dataset, 15,000 to 20,000 human rows in all, with the 3,458 synthetic records repeated to stay 30 to 40% of rows. Try 1:1, 1:3 and 1:5 synthetic to human; 0.4.1's recipe otherwise, 3 epochs instead of 5.

## Training on Colab from the VM

Timing and saving (2026-12-26): two seeds side by side at 512 tokens with `--gradient-checkpointing` took 33 minutes a pass on an A100, and averaging plus every test 21 minutes more, so three passes do not fit a two-hour run. If time is short, stop the trainers after a finished pass: `--average` needs only each run's `checkpoint/best`. To bring files home, call `google.colab.files.download` for all of them in one cell, click Allow when Chromium asks about several files (it waits silently, and only a screenshot shows it), and do not run that cell again until they have arrived, which cancels them.

How an agent runs it from the VM (2026-12-21): open `colab.research.google.com/github/CarlFreeAiEngineer/DecisionGator/blob/main/colab/retrain.ipynb` in the desktop's Chromium (Google signed in with the stored password; it is often signed out in the morning), set the cells' text through the page's `monaco.editor.getModels()` over the debugging port, then Ctrl+F9 and "Run anyway". The notebook asks for an A100, but when none is free Colab connects an L4 (24 GB) and from then on keeps L4 as the notebook's type: interrupt, set Runtime > Change runtime type back to A100 and Save, end the L4 session under Manage sessions ("Too many sessions" otherwise), then Run all again. On 2026-12-21 the second try got an A100 within a minute. On 2026-12-22 no A100 or G4 was free in three tries, and the L4 did the job: 19 GB used, about 8 minutes a pass (an A100 takes 5), so let the L4 run instead of trying again. A click on "Run all" starts it (Ctrl+F9 sent by a program did nothing that day), and Colab's Terminal button shows progress: `tail -c 700 train.log`. On 2026-12-23 an A100 came at once and two seeds ran side by side on it (39 of 40 GB, about 9 minutes a pass each), which is the way to do two seeds. A command goes into the Terminal as a `paste` event on its `.xterm-helper-textarea` plus Enter; typed keys do not arrive. Editing a cell that is already queued has no effect (the old text runs): press its run button again. Getting results out: print a base64 tar in a cell and read `.output` from the page. On 2026-12-24 only an L4 was free; two runs do not fit it together, not even one training while another is being tested (out of memory), so go strictly one after the other, about 30 minutes each with tests. **Never press a cell's run button, or Ctrl+Enter, while results sit in `/content/DecisionGator`:** the page may run the cell's old text, and the setup cell begins with `rm -rf DecisionGator`. That cost a finished model on 2026-12-24. Copy each finished run to another folder at once, and work from the Terminal. On 2026-12-25 Google was signed out: `desktopia --transport vnc://EmeraldVM-DecisionGator type-secret google/freeideas/password --element N` types the stored password (the local screen is not supported on Linux; check that the box is not empty, as the page can redraw and drop it), then press Next. Asking for an A100 gave a T4, which is too small: set Runtime > Change runtime type to L4 yourself, and end the T4 session under Manage sessions if Colab says "Too many sessions". One started script that trains, copies and scores everything in turn (both seeds, their average, 0.4.1) needs no further presses. Allow 95 minutes for that on an L4. Results came out as a base64 tar printed by a cell. To keep a model, upload it from the Terminal instead of `files.download`, which did not start.

**Before signing in to Google** (2026-12-30): if the browser is signed out, the stored password may send a prompt to the owner's iPhone. Ask with `ask.py send --kind phone` first and type it only after his Send (FrontDesk's `specs/accounts.md`).

Easier since 2026-12-29: the relay. Start the `colabmcp` cell in the notebook once from the browser, then every command goes through `colabmcp run_shell '...'` with no page involved, and long jobs run as background jobs. Two traps: give each job that runs beside another its own `UV_PROJECT_ENVIRONMENT` (two `uv run` in one folder rebuild the same `.venv` under each other and break it), and do not stop jobs with `pkill -f NAME`, which also kills the shell that carries the command; use the process numbers. At the end `colabmcp down` gives the machine back; it waits until Colab has let go, about a minute (keep the notebook page open until then).

## Where the full-size checkpoints are

Training starts from these, and they are too large for GitHub. They are on the owner's Google Drive, in `My Drive/DecisionGator/`:

- `checkpoints/v4-large/`: 0.4.0 at full size, the starting point of 0.4.1 (its compressed form), 0.4.2 and 0.4.3. Copy it to `runs/v4-large/` to use the commands in the reports.
- `checkpoints/evidence-new-large/`: the large evidence checker, the teacher of `evidence-check-0.2`. Its ONNX form was deleted; export it again if needed.
- `checkpoints/human-v15-avg/`: the dropped 0.5 candidate at full size, with its scores.
- **Not there yet: human-v16-avg, which is 0.5.0** (2026-12-29). It is in `full/` on [Hugging Face](https://huggingface.co/freeideas/DecisionGator/tree/main/full) and on the web host outside the public folder, `ace@ordinarydata.com:DecisionGatorWeights/human-v16-avg/` (`weights/` full size, `model/` compressed, `res/` scores).
- `0.4.3/`: the guard model's checkpoint and its two unpublished wheels.

Put a new checkpoint there as soon as a run is worth keeping, and delete the local copy once it reads back from another computer. The two 0.4.2 candidates (`v4.2`, `v4.2-ft`) and the first large evidence checker were deleted on 2026-12-27; their scores are in `reports/`.
