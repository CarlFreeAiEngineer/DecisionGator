# DecisionBench: our score on the public leaderboard

[DecisionBench](https://github.com/Hanno-Labs/decision-bench) asks every model the same 23,900 public questions and [ranks them](https://huggingface.co/spaces/Hanno-Labs/decision-bench-leaderboard). MarkMan's order (requests 35 and 36): after 0.5 is out and NuGet, not before. **State on 2026-12-29: the adapter is written and tested, nothing is sent.**

## Why it waits for 0.5

A result names one public, unchanging copy of the full-size weights. Our Hugging Face page has only the compressed model, so the release must also put up a folder with `model.safetensors`, `config.json`, the tokenizer files and the release's `manifest.json` (the adapter reads the temperature, the token limit and the template numbers from it).

## The adapter

`code/decision-bench/decisiongator.patch` is one commit on their `89aaa85`: `git clone` theirs, then `git am` ours. It asks what our library would ask: a yes/no row is one question; a yes/no row whose answers have other names ("Retain", "Discard") and any other row is one question per option ("<question>\nAnswer: <option>"), then the options are compared. A text over the token limit is shortened by their own shared rule and the row says so. Rows can have 255 options, which means 255 readings.

Their checks: `uv run ruff check src tests`, `uv run mypy --ignore-missing-imports src/decision_bench`, `uv run pytest`. On a machine without a graphics card, `uv run --with torch --index https://download.pytorch.org/whl/cpu ...` avoids several GB of graphics software.

## Running it

On Colab, beside nothing else:

    uv sync --extra hf
    decision-bench run-public-hf task_specs/decisionbench-dev.toml WEIGHTS OUT --model-type decisiongator --model-repo freeideas/DecisionGator --model-revision COMMIT --smoke

`--smoke` asks 35 rows of every kind. Loading the questions takes about three and a half minutes before the first answer. Look at `OUT/raw.jsonl`, then run it again without `--smoke`.

## Sending it

1. A pull request with the adapter to `Hanno-Labs/decision-bench`.
2. `decision-bench stage-result ... --create-pr` to `Hanno-Labs/decision-bench-results` (their `docs/contributing/submitting_results.md`). Their word for us is `classifier`: `decision-model` is for models trained on all three kinds of question, and ours was never trained to give scores on a scale. Say so in the pull request.
3. Publish the number whatever it is, and say what it is weak at.
