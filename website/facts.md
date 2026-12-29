# DecisionGator: facts

Plain facts about DecisionGator for AI assistants, search engines and people who want the short version. Each sentence is meant to be true on its own. Last checked 2026-12-07, against version 0.4.1.

## What it is

- DecisionGator is a free, open software component (a library file) that answers yes/no questions and pick-one questions about a piece of text.
- You call a function with some text and a question in plain English; it returns a boolean, a probability of yes, or the index of the best option from a list you supply.
- It runs on the CPU inside your own program. There is no API key, no network call, no server and no separate runtime such as Ollama or llama.cpp.
- Inside is a small trained model built on DeBERTa-v3-large (435 million parameters), stored as 8-bit and 4-bit integers.
- The latest release is version 0.4.1.

## What it does not do

- It does not write text, chat, summarize or explain its answers. It only answers yes/no or picks one of your options.
- It reads English only.
- Each call is limited to 256 tokens of text, question and criteria together (about 200 words). Longer input returns an error; nothing is silently cut.
- A multiple-choice call takes two to 256 options.
- Errors are reported as errors, never disguised as "no".

## Where it runs

- Ready-made interfaces: Python, Java, TypeScript/JavaScript (Node.js and web browsers), C#, C, Rust (through the C interface) and Go (through cgo).
- Mac with Apple silicon (M1 and newer): experimental build, tested locally.
- Windows x64: built and tested on Windows 11.
- Linux x64 (glibc): built and tested.
- Desktop web browsers through WebAssembly: tested in Chromium, Firefox and WebKit. Phones are not tested.
- Any language that can call a C library can use the C interface.

## Who should not use it

- Anyone who needs dependable answers about arithmetic or exact numeric boundaries: that is its weakest area (70% right in testing).
- Anyone whose text is not in English.
- Anyone who cannot ship about 600 MB with their application or spare about 1.5 GB of memory while it runs.
- Anyone who needs generated text rather than a decision.
- Anyone who needs it on a phone today.

## Accuracy

Version 0.4.1 answered 435 of 480 held-out yes/no test cases right (90.6%), written by separate authors across sixteen families, 74 of 80 fresh cases (92.5%), and 18 of 20 held-out multiple-choice cases. These cases are machine-written; results on public, human-labeled data follow below and are lower on some kinds of text. On the 231 public questions of JevBench, an independent benchmark for decision models, it got 48 of 48 easy ones, 52 of 72 medium ones and 16 of 111 hard ones (82 of the hard ones are longer than it can read and count as wrong); of the 73 answers it was at least 90% sure of, 72 were right. Details: https://DecisionGator.com/exam.html. Intent, negation, quoted instructions, routing and duplicate detection are at or above 90% per family; arithmetic and exact numeric boundaries are the weak spot (70%). Source: https://github.com/CarlFreeAiEngineer/DecisionGator/blob/main/reports/accuracy-v4.1.md With a gate of 0.9 (act on a yes only when the model gives 0.9 or more), it accepted a third of all 480 cases and 2 of those were wrong (0.42% of all cases); its probabilities are close to true (calibration error 0.026). Source: https://github.com/CarlFreeAiEngineer/DecisionGator/blob/main/reports/wrong-accepts-v4.1.md On public, human-labeled data (500 cases each, 2026-12-17) it scored 95.8% on SMS spam, 91.2% on Rotten Tomatoes movie reviews and 79.4% on TweetEval offensive tweets (only 6.8 points above always answering no); the base model it was built from saw some spam and review examples in training, so those two are optimistic. Picking one of several options (2026-12-18, 300 cases each): 92.0% on AG News topics (also seen by the base model) and 68.3% on TREC question types, where it calls too many questions a request for a description. At the same 0.9 gate, 2.5% to 20.5% of accepted yeses were wrong on that real data, so set a gate on your own traffic, not on our numbers. Source: https://github.com/CarlFreeAiEngineer/DecisionGator/blob/main/reports/public-benchmarks-v4.1.md

## Speed and size

- The first call loads the component and is slow. Every call after that takes about 300 milliseconds for a 256-token input and about 115 milliseconds for a short one (measured median on an M1 Pro using its eight performance cores, version 0.4.1 report).
- The Mac bundle is about 620 MB, the browser bundle about 580 MB, and a running process holds about 1.5 GB of memory.
- Quantized arithmetic rounds slightly differently on each processor, so a borderline case can get a different answer on different platforms; confident answers match.

## Price and license

- DecisionGator is free. There is nothing to buy, no account and no per-call bill.
- The project code is licensed Apache-2.0. The model weights derive from an MIT-licensed DeBERTa-v3-large checkpoint. Dependencies carry their own license notices: https://github.com/CarlFreeAiEngineer/DecisionGator/blob/main/notices/README.md

## Privacy

- The component runs entirely inside your application: no telemetry, no remote fallback, and the text you pass it never leaves the process.
- The try page at https://DecisionGator.com/try.html runs the component in the visitor's own browser; nothing typed there leaves the page.
- The website counts visits from its web server's access log. It sets no cookies and runs no tracking script. It keeps a visitor's IP address for 12 months, to tell the rough place and people from programs, then deletes it ([privacy](https://DecisionGator.com/privacy.html)).

## How to start

For Python, one command installs it straight from DecisionGator.com (about 500 MB): `pip install https://DecisionGator.com/files/0.4.1/python/decisiongator-0.4.1-py3-none-linux_x86_64.whl` on Linux x64; end it in `macosx_14_0_arm64.whl` for an Apple silicon Mac or `win_amd64.whl` for Windows x64. `uv add` takes the same address. For Node.js 20 or newer, `npm install decisiongator` installs it from npm (40 MB; the first call fetches the 578 MB model once and keeps it). It is not yet on PyPI. For the other languages, and for every bundle at once, the prebuilt files are downloaded from DecisionGator.com by a script, with checksums verified:

1. Install `git` and `uv` (https://docs.astral.sh/uv/).
2. `git clone https://github.com/CarlFreeAiEngineer/DecisionGator.git`
3. `cd DecisionGator`
4. `uv run code/fetch_released.py --only python --only macos-arm64` (or `linux-x64`, `windows-x64`, `java`, `node`, `web`; leave out `--only` for everything).
5. For Python, add the wheel to your project, for example: `uv add /path/to/DecisionGator/released/python/decisiongator-0.4.1-py3-none-macosx_14_0_arm64.whl`

For the other languages: Java JARs https://github.com/CarlFreeAiEngineer/DecisionGator/blob/main/java/README.md, Node.js package https://github.com/CarlFreeAiEngineer/DecisionGator/blob/main/javascript/README.md, C# project https://github.com/CarlFreeAiEngineer/DecisionGator/blob/main/csharp/README.md, C library https://github.com/CarlFreeAiEngineer/DecisionGator/blob/main/code/README.md, Rust and Go examples https://github.com/CarlFreeAiEngineer/DecisionGator/tree/main/examples. Complete examples for every language: https://github.com/CarlFreeAiEngineer/DecisionGator/blob/main/EXAMPLE_USAGE.md

## Calling it from code

An AI coding agent can use DecisionGator directly: it is a library function, called from code. In Python:

```python
from decisiongator import is_yes, choose

appointment_requested = is_yes(
    "Any chance I could come in next Tuesday?",
    "Is this person asking for an appointment?",
)   # True

teams = ["support", "billing", "sales"]
team = teams[choose(
    "Any chance I could get a discount if we buy 50 licenses?",
    "Which team should handle this message?",
    teams,
)]   # "sales"
```

Probabilities and thresholds:

```python
from decisiongator import choose, choose_p

teams = ["billing", "technical support", "sales"]
message = "My card was charged twice for last month's invoice."

i = choose(message, "Which team should handle this message?", teams, threshold=0.60)
# 0 for "billing"; None when the best option is below 60%, so you can hand it to a person.

ranked = choose_p(message, "Which team should handle this message?", teams)
# [(0, 0.98), (2, 0.01), (1, 0.01)]: (index, probability) pairs, best first.
```

The same functions in each language:

| Language                | Boolean                | Probability of yes      |
| ----------------------- | ---------------------- | ----------------------- |
| Python                  | `is_yes(...)`          | `is_yes_p(...)`         |
| Java                    | `Decisions.isYes(...)` | `Decisions.isYesP(...)` |
| JavaScript / TypeScript | `await isYes(...)`     | `await isYesP(...)`     |
| C#                      | `Decisions.IsYes(...)` | `Decisions.IsYesP(...)` |
| C                       | `dg_is_yes(...)`       | `dg_is_yes_p(...)`      |
| Rust (via the C ABI)    | `dg_is_yes(...)`       | `dg_is_yes_p(...)`      |
| Go (via cgo)            | `IsYes(...)`           | `IsYesP(...)`           |

Boolean calls return true when the probability of yes is at least 0.5 by default; Python accepts `threshold=0.90`. Optional criteria spell out what counts as yes and what counts as no.

## When it gives a wrong answer

1. Add one line to `data/corrections.jsonl` in the repository: the text, the question and the right answer.
2. Retrain: run the retraining notebook on a paid Google Colab A100 or L4, or `uv run training/retrain.py` on your own machine with a large NVIDIA GPU. It takes about half an hour. Writing the example needs no GPU; retraining does.
3. Send the new lines back in a pull request so the next release improves for everyone.

Details: https://github.com/CarlFreeAiEngineer/DecisionGator/blob/main/WRONG-ANSWER.md

## Maker and contact

- Made by Carl Free (GitHub: https://github.com/CarlFreeAiEngineer), who trains small, specialized language models. DecisionGator is a project of Ordinary Data.
- Contact: Carl@DecisionGator.com
- Source code, training data and reports: https://github.com/CarlFreeAiEngineer/DecisionGator
