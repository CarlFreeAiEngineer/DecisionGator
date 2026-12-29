# DecisionBench: our score on the public leaderboard

[DecisionBench](https://github.com/Hanno-Labs/decision-bench) asks every model the same 23,900 public questions and [ranks them](https://huggingface.co/spaces/Hanno-Labs/decision-bench-leaderboard). MarkMan's order (requests 35 and 36): after 0.5 is out and NuGet, not before. **State on 2026-12-29: the adapter is written and tested, 0.5.0 is out with its full-size weights, nothing is sent yet.**

## The weights it names

A result names one public, unchanging copy of the full-size weights. For 0.5.0 that is the folder `full/` of [our Hugging Face page](https://huggingface.co/freeideas/DecisionGator/tree/fe7c72c5fc8c766c7946cc4b2094d93353ed873c/full), commit `fe7c72c5fc8c766c7946cc4b2094d93353ed873c`: `model.safetensors`, `config.json`, the tokenizer files and the release's `manifest.json` (the adapter reads the temperature, the token limit and the template numbers from it). The adapter was tried on these weights before they were in a subfolder: check that it can be pointed at one, else download the folder first and give it as WEIGHTS.

## The adapter

`code/decision-bench/decisiongator.patch` is one commit on their `89aaa85`: `git clone` theirs, then `git am` ours. It asks what our library would ask: a yes/no row is one question; a yes/no row whose answers have other names ("Retain", "Discard") and any other row is one question per option ("<question>\nAnswer: <option>"), then the options are compared. A text over the token limit is shortened by their own shared rule and the row says so. Rows can have 255 options, which means 255 readings.

Their checks: `uv run ruff check src tests`, `uv run mypy --ignore-missing-imports src/decision_bench`, `uv run pytest`. On a machine without a graphics card, `uv run --with torch --index https://download.pytorch.org/whl/cpu ...` avoids several GB of graphics software.

## Running it

On Colab, beside nothing else:

    uv sync --extra hf
    decision-bench run-public-hf task_specs/decisionbench-dev.toml WEIGHTS OUT --model-type decisiongator --model-repo freeideas/DecisionGator --model-revision COMMIT --smoke

`--smoke` asks 35 rows of every kind. Loading the questions takes about three and a half minutes before the first answer. Look at `OUT/raw.jsonl`, then run it again without `--smoke`.

The whole set should take about 45 minutes on an A100, going by the sample below.

## What to expect: about 54%

On 2026-12-29 human-v16 (now 0.5.0) answered 2,064 questions drawn at random: **54.0% right** (the full score should fall between 52% and 56%); guessing would get 24.5%. On the published results of that day (57 entries, 23% to 85%) this is the middle, near place 32. It is well above the one other entry built on the same kind of base model (`open-jev-deberta-v3-large`, 38%) and the GLiNER models (25% to 34%), and well below the leader, which is also small (`bosun-v3.1-1.7b`, 85%).

- By kind: yes/no 71.5% (583), choosing 49.2% (1,334), points on a scale 27.9% (147).
- Strong: threats 97% (103), workflow decisions 79% (202), picking a tool 75% (191), bounded values 65% (176).
- Weak: relevance scores 28% (192), how toxic 28% (101), patent sections 38% (172), facts joined from several texts 8% (24).

No setting was tuned on these questions.

## Sending it

1. A pull request with the adapter to `Hanno-Labs/decision-bench`.
2. `decision-bench stage-result ... --create-pr` to `Hanno-Labs/decision-bench-results` (their `docs/contributing/submitting_results.md`). Their word for us is `classifier`: `decision-model` is for models trained on all three kinds of question, and ours was never trained to give scores on a scale. Say so in the pull request.
3. Publish the number whatever it is, and say what it is weak at.
