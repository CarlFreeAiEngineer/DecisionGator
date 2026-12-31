# DecisionGator 🐊

## Your software probably needs this.

## A Jev-like local AI inside a single .dll or .so

You’re building an application. A user types, “Any chance I could come in next Tuesday?” Your software needs to make one simple decision: is this person asking for an appointment?

Do you really have to get an API key, ship their POTENTIALLY PRIVATE text across the internet to a company they've never heard of, and pay for an API call just to answer that? Or integrate with Ollama or TensorFlow, manage a separate runtime, and turn a simple question into an infrastructure project? And most of the time, you end up BEGGING for JSON!

<img src="images/begging.jpg" alt="A developer on their knees begs a smug AI robot holding a coffee mug: Please. Just valid JSON." width="600">

```prompt
User text: "Any chance I could come in next Tuesday?"

Is this user asking for an appointment?

Please return ONLY valid JSON: {"appointment_requested": true}
Use false if the answer is no. An actual boolean, not the string "false".
No explanation. No Markdown. No triple-quoted code fences. No extra keys.
Do not say "Certainly!"; just skip to the JSON.

Please. I have a family. Just valid JSON... I'm begging you.
```

You're thinking: “I wish I could just load a normal library and call a normal function.”

**NOW YOU CAN!** In MANY languages and platforms; python example:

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

**Install it in one line** (Python, about 500 MB): `pip install https://DecisionGator.com/files/0.5.0/python/decisiongator-0.5.0-py3-none-linux_x86_64.whl` on Linux x64; end it in `macosx_14_0_arm64.whl` on an Apple silicon Mac or `win_amd64.whl` on Windows x64. **For Node.js: `npm install decisiongator`** (40 MB; the first call fetches the 578 MB model once). **For C#:** `curl -O https://DecisionGator.com/nuget/nuget.config`, then `dotnet add package DecisionGator` (the same sizes; [already have a `nuget.config`?](csharp/README.md#install-it)). Other languages: [below](#languages-and-platforms).

**Don't take our word for it: [try it in your browser](https://DecisionGator.com/try.html).** Change the text or the question, press Run, and it answers on your own CPU. Nothing you type leaves the page.

**DecisionGator is a SOFTWARE COMPONENT, not an AI!** OK, there is a small trained model inside, but it is so small and insulated that you don't need to know about it. There is no chat, no prompt, no agent, and nothing to "talk to": it's a function that takes text and a question and returns a boolean, or picks one option from a list. Ship it with your application and call a function. The same way your grandfather used software components: a library, some arguments, a return value. The kind of thing you did back in the 1990s.

**No Ollama. No llama.cpp. No TensorFlow, No agent harness. No network! Just a goddamn software component!**

**It's like a regex library.** Every language has one. You hand it a pattern and some text, and you get back a boolean. Nobody runs a regex server, nobody has a regex API key, and nobody thinks of it as AI. DecisionGator is the same kind of thing, except the pattern is a question in plain English: `is_yes(text, "Is this person asking for an appointment?")`. Reach for it on the day the regex stops working. Which, for human language input, is TODAY.

**The silent half of the brain.** In split-brain patients only one hemisphere can talk; the other still answers questions correctly, by pointing, and never explains itself ([CGP Grey explains](https://www.youtube.com/watch?v=wfYbgdo8e-8)). Language models are the talking half. DecisionGator is the silent half: it reads, decides, points at yes or no or one of your options, and says nothing else. Give your code both.

**If you know [JEV](https://www.jevai.org/)** from TypeSafe AI: the brain under the hood is similar, a small classifier that takes text plus a question and returns a typed answer with a probability instead of generating prose ([LangChain's write-up](https://www.langchain.com/blog/building-a-harness-with-jev)). But JEV is a paid API on someone else's server. DecisionGator is a library file in your build. For a working programmer that is a night-and-day difference: no account, no network, no bill, no one else's outage, and the model is yours to retrain.

## Languages and platforms

**An offline yes/no decision component for your software.** Ready-to-use interfaces for **Python, Java, TypeScript/JavaScript, C#, C, Rust, and Go** run on Apple silicon Macs, Windows x64, and Linux x64. The C interface also makes bindings possible for C++, Swift, Ruby, and other languages that can call C libraries.

| Platform             | Library     | Status                                  |
| -------------------- | ----------- | --------------------------------------- |
| Mac M1 and newer     | `.dylib`    | Experimental build, tested locally      |
| Windows x64          | `.dll`      | Built and tested on Windows 11          |
| Linux x64, glibc     | `.so`       | Built and tested on Omarchy Linux       |
| Desktop web browsers | WebAssembly | Tested in Chromium, Firefox, and WebKit |

**The same trained weights everywhere.** Native applications and browsers use the same decision data, tokenizer, and rules, with tested agreement between their answers.

Want a single file? A [one-file build](code/standalone/README.md) puts the model and runtime inside the library itself (Windows x64 tested so far).

The component runs on a CPU. Your application needs no separate runner or GPU setup. See [release bundles](released/README.md) for packaging details.

The same call, from whatever you already write in:

```java
Decisions.isYes(text, "Is the customer asking to cancel?")      // Java
```

```typescript
await isYes(text, "Is this reporting a service outage?");        // TypeScript / Node.js
```

```csharp
Decisions.IsYes(text, "Is the customer asking to cancel?")       // C#
```

```c
dg_is_yes(text, strlen(text), q, strlen(q), NULL, &yes);         /* C */
```

```rust
dg_is_yes(text.as_ptr(), text.len(), q.as_ptr(), q.len(), null(), &mut yes)  // Rust
```

```go
IsYes(text, "Is the customer asking to cancel?", nil, 0.5)       // Go, via cgo
```

**On .NET with `Microsoft.Extensions.AI`?** `new DecisionGatorClient()` is an [`IDecisionClient`](csharp/DecisionGator.Extensions.AI/README.md) that runs inside your program instead of calling a server.

**Even inside a web browser**, with the text never leaving the user's device:

```javascript
import { isYes } from "decisiongator/web";
```

Complete, runnable examples for every language, including probabilities, criteria, thresholds, and multiple-choice decisions, are in [EXAMPLE_USAGE.md](EXAMPLE_USAGE.md).

## Your answer. Your rules.

Supply different content and a yes/no question on each call. Optional criteria let you spell out what counts as yes or no. The first call loads the component and is slow; every call after that reuses it and takes about 300 milliseconds on a laptop CPU for a 256-token input and about 115 for a short one (measured p50 on an M1 Pro using its eight performance cores with 0.4.1, whose model has the same size and shape, see [the 0.4.1 report](reports/accuracy-v4.1.md)). Longer texts take longer: about 450 tokens took 2.5 seconds on an 8-core server.

| Language                | Boolean                | Probability of yes      |
| ----------------------- | ---------------------- | ----------------------- |
| Python                  | `is_yes(...)`          | `is_yes_p(...)`         |
| Java                    | `Decisions.isYes(...)` | `Decisions.isYesP(...)` |
| JavaScript / TypeScript | `await isYes(...)`     | `await isYesP(...)`     |
| C#                      | `Decisions.IsYes(...)` | `Decisions.IsYesP(...)` |
| C                       | `dg_is_yes(...)`       | `dg_is_yes_p(...)`      |
| Rust (via the C ABI)    | `dg_is_yes(...)`       | `dg_is_yes_p(...)`      |
| Go (via cgo)            | `IsYes(...)`           | `IsYesP(...)`           |

**Several options instead of yes or no?** `choose` returns the index of the best option and `choose_p` the whole ranking, best first, with probabilities that sum to one:

```python
from decisiongator import choose, choose_p

teams = ["billing", "technical support", "sales"]
message = "My card was charged twice for last month's invoice."

i = choose(message, "Which team should handle this message?", teams, threshold=0.60)
# 0 for "billing"; None when the best option is below 60%, so you can hand it to a person.

ranked = choose_p(message, "Which team should handle this message?", teams)
# [(0, 0.98), (2, 0.01), (1, 0.01)]: (index, probability) pairs, best first.
```

Java is `Decisions.choose(...)` and `Decisions.chooseP(...)`, JavaScript `choose`/`chooseP`, and C `dg_choose`/`dg_choose_p` with caller-owned output arrays and nothing to free. A deferred choice is `-1` outside Python.

**`choose` reads the text once per option**, each on its own, so the order you list the options in does not change the answer (checked 2026-12-26: 15 messages, ten options, six orders, no probability moved in its first three decimals). It also means that 15 options take about 15 times as long as one yes/no question. With no training at all, 0.4.1 sorted 133 of 150 customer messages (88.7%) into 15 categories, as well as a small classifier trained on 20 to 50 labeled examples of each; for a flood of messages, use it to get started and then train that classifier ([how, with the numbers](https://DecisionGator.com/tickets.html)).

**P means probability of yes**, from zero to one. Boolean calls return true when that probability is at least **0.5** by default. Python accepts `threshold=0.90`; Java accepts a threshold overload, as above; C offers `dg_is_yes_at_threshold`. Choose a threshold using examples from your application, or use probabilities to reserve an uncertain range for review. The right one differs a lot: on real text, 3.7% of 0.5.0's yeses at 0.9 or more were wrong for movie reviews and 23.8% for offensive tweets ([how to pick yours](https://DecisionGator.com/threshold.html)). Errors are reported separately, never disguised as “no.”

**Getting started takes three commands and no compiler.** Clone the repository, download the prebuilt binaries for your platform (or all of them), then install the package for your language from `released/`:

```text
git clone https://github.com/CarlFreeAiEngineer/DecisionGator.git
cd DecisionGator
uv run code/fetch_released.py --only python --only macos-arm64   # or linux-x64, windows-x64, java, node, web; omit --only for everything
```

To try it first, [examples/](examples/README.md) has a small program for every language that runs with one command after the download (`--for java`, `--for node`, and so on fetch only what that example needs). To use it in your project, install a [Python wheel](released/python/README.md), add the [Java JARs](java/README.md), run `npm install decisiongator` for [Node.js](javascript/README.md), add the [C# package](csharp/README.md), link the [C library](code/README.md), or call it from [Rust](examples/rust/) or [Go](examples/go/). The prebuilt bundles are too large for GitHub, so fetch them into `released/` with `uv run code/fetch_released.py` (they come from [DecisionGator.com](https://DecisionGator.com/), checksum-verified). Node.js is [on npm](https://www.npmjs.com/package/decisiongator); the C# package comes [from our own site](csharp/README.md#install-it) until it is on nuget.org; the other registries come later. For custom bundles and explicit resource management, see [the interface specification](specs/component-api.md).

## How it compares

Every row below can answer "is this person asking for an appointment?" The differences are the painful parts: what you have to set up, what shape the answer comes back in, and what you do when it's wrong.

| | Setup | The answer comes back as | Offline | Wrong answer? |
| --- | --- | --- | --- | --- |
| **DecisionGator** | Add a library | A boolean | Yes | [Add data, retrain](WRONG-ANSWER.md) |
| **Jev** (TypeSafe AI) | API key, waitlist, network | Typed answer + probability | No | Can't; it's hosted |
| **Laya** (Convai Innovations) | Python package, PyTorch | Typed answer + probability | Yes | Fine-tune in a notebook |
| **Gemini Decision 2** (Google) | API key, billing, network | A probability per option | No | Can't; it's hosted |
| **Nemotron 3.5 Decision** (NVIDIA) | 8B model, GPU, vLLM or similar | A probability per option | Yes | Fine-tune with NeMo |
| **Regex / keywords** | None | A boolean, for cases you thought of | Yes | Add a pattern, break another |
| **LLM API** | API key, billing, network | JSON, if you beg | No | Prompt harder and hope |
| **Local LLM** (Ollama, llama.cpp) | Runtime, model files, GPU | JSON, if you beg | Yes | Prompt harder and hope |
| **Needle 3** (Cactus) | Python package or C library | JSON tool call | Yes* | LoRA fine-tune |
| **Zero-shot NLI model** | PyTorch or ONNX, in Python | Logits you threshold | Yes | Write the training code |

\* Needle's engine binary sends telemetry unless you turn it off.

Numbers are from each project's own published material as of September 2026 (Google's and NVIDIA's rows: December 2026) and will drift; check the source before relying on them.

What the table hides:

- **Jev** answers the way DecisionGator does: a typed answer with a probability, no begging. But it is a hosted service with a waitlist and a per-call bill, your users' text leaves your machine every time, and you cannot retrain it.
- **Laya** is the free, open version of Jev, and it runs on your own machine. In [our side-by-side test](reports/laya-comparison.md) on a laptop CPU it was less accurate (69% against DecisionGator's 90.6%) and no faster on yes/no questions. It needs Python and PyTorch, and downloads its model from Hugging Face on first use. DecisionGator is a file you drop into your project; any programming language.
- **Gemini Decision 2** (Google DeepMind, released 2026-12-15) answers like DecisionGator, a probability per option and no text, and scores 79 on Artificial Analysis's Decision Index. It is reached only through Google's API: $0.10 per million input tokens, a network call each time, and your users' text on Google's servers ([announcement summary](https://hol.org/blog/gemini-decision-2)).
- **Nemotron 3.5 Decision** (NVIDIA, released 2026-12-15) is open and can run on your own machines, but it has 8 billion parameters, about 18 times DecisionGator's 435 million, and NVIDIA's own speed figure is for a data-center GPU ([NVIDIA's post](https://developer.nvidia.com/blog/nvidia-nemotron-3-5-decision-brings-fast-accurate-decisions-to-ai-agents/)). DecisionGator runs on an ordinary CPU, inside your program.
- **Regex and keyword matching** works until someone writes "no rush, but could I come in Tuesday?" Every odd case needs another pattern, and each new pattern breaks an old one.
- **A hosted LLM** is the most flexible option. It also means an API key, a bill, a network connection, your users' text on someone else's server, and begging for JSON.
- **A local LLM** (Ollama, llama.cpp) removes the network and the bill, but you still install a runtime, manage model files, want a GPU, and beg for JSON.
- **Needle 3** is built for a different job: tool calling on phones and small devices. You can force a yes/no out of it, but there is no simple yes/no function. Its engine is free only for small companies and sends usage data unless you turn that off.
- **A zero-shot NLI model** such as `facebook/bart-large-mnli` is free, but you write the setup, thresholds, and packaging yourself, in Python. DecisionGator is that work done once, for seven languages.

## What if this gives a wrong answer?

# GREAT! 🐊

**That means you can add training data, retrain the model yourself easily right here in this project, and contribute your training data to the project so the whole world can benefit!**

**👉 [What to do when DecisionGator gives you a wrong answer](WRONG-ANSWER.md)**

A wrong answer from a closed API is a dead end: you file a ticket and hope. A wrong answer here is an improvement you can make yourself:

1. **Write it down.** Add one line to [`data/corrections.jsonl`](data/corrections.jsonl): the text, the question, and the right answer. That is the only file you edit.
2. **Retrain.** Open [the retraining notebook](https://colab.research.google.com/github/CarlFreeAiEngineer/DecisionGator/blob/main/colab/retrain.ipynb) on a paid Google Colab A100 or L4 and run all cells, or run `uv run training/retrain.py` on your own machine with a large NVIDIA GPU. About half an hour later you download a new model, with a table showing every test score next to version 0.4.1's (the recipe it follows; [0.5.0's](specs/model-and-training.md#how-050-was-trained) adds more data and takes about two hours).
3. **Share it.** Send your new lines in a pull request and the next release gets better for everyone.

**We did it ourselves:** on questions about real contracts it was right 3 times in 4; 1,264 examples and an hour and a half later, 9 times in 10. [What it took, and what it did not fix](https://DecisionGator.com/contracts.html). That model is now version 0.5.0.

**Open weights. Open training data. Open recipes.**

You need no GPU and no machine-learning expertise to contribute an example; only retraining needs the GPU. You can also retrain privately without sharing your data. A correction is useful evidence, not a guaranteed fix: the test scores show whether it helped without breaking anything else.

The released model is also [on Hugging Face](https://huggingface.co/freeideas/DecisionGator), with [a page to try it in your browser](https://huggingface.co/spaces/freeideas/DecisionGator). Our training data is open; that does not mean we possess the upstream pretraining corpus. See [contribution and training details](specs/open-training.md).

## What you can use today

The experimental Mac bundle is about **620 MB** and the browser bundle about **580 MB**, and a running process holds about 1.5 GB. **Coming from 0.4.1? Set your cutoffs again.** Version 0.5.0 is right more often, but it is sure more often than 0.4.1 was, and when it is at least 90% sure of a yes it is wrong more often: 25 of 105 such yeses on offensive tweets (0.4.1: 9 of 44) and 5 of 188 on our main test (2 of 161). If your program acts on a cutoff, test it on your own texts and set it again ([what changed](https://github.com/CarlFreeAiEngineer/DecisionGator/releases/tag/v0.5.0)).

Version 0.4.0 moved to a 435M-parameter DeBERTa-v3-large foundation because accuracy was the priority; version 0.4.1 stores those weights as 8-bit and 4-bit integers, which made it smaller and faster at a small cost in accuracy; version 0.5.0 trains the same model further, partly on text labeled by people, and reads 512 tokens at a time instead of 256. Quantized arithmetic rounds slightly differently on each processor, so a borderline case can get a different answer on different platforms; confident answers match. Both run entirely inside your application, with no telemetry, remote inference fallback, or per-call bill. Browser assets are delivered with your web app. Training ran on a Google Colab A100 (the M1 Pro could not hold the large model). Project code is Apache-2.0 and the weights derive from an MIT-licensed DeBERTa-v3-large checkpoint; dependencies carry their own [license notices](notices/README.md), which also record a training-data caveat from the upstream model card.

**Accuracy is measured, not guaranteed:** version 0.5.0 answered **438 of 480 held-out yes/no test cases (91.2%)** written by separate authors across sixteen families, **75 of 80 fresh cases (93.8%)** and **all 20 held-out multiple-choice cases**; 0.4.1 scored 90.6%, 92.5% and 18 of 20. Those tests are synthetic and machine-authored. On public, human-labeled data it scored 98.6% on SMS spam (0.4.1: 95.8%), 91.2% on movie reviews (91.4%) and 83.8% on offensive tweets (79.4%); on questions about real contracts 91% (75% on short passages); picking one of several options, 91.3% on news topics (92.0%) and 71.7% on question types (68.3%). See [every number, better and worse](reports/retrain-human-v5.md#human-v16-human-v15-without-measuring-hate-speech-two-seeds-and-their-average-2026-12-29). Not measured again since 0.4.1: speed on a laptop, and [JevBench](https://github.com/fstandhartinger/jevbench), an independent benchmark for decision models, where 0.4.1 got all 48 easy questions, 52 of 72 medium ones and 16 of 111 hard ones, 82 of which were longer than the 256 tokens it could read ([the exam](https://DecisionGator.com/exam.html)). Arithmetic and exact numeric boundaries were its weak spot (70%); do not rely on them.

The current version handles English text, yes/no questions, and multiple choice over caller-supplied options. Other decision types come later.

Building it? Start with the [developer specifications](specs/README.md).

## Experimental: is your chatbot making things up?

A second, separate model checks a language model's reply against the text it was written from (a chat history, notes, a source document) and flags, sentence by sentence, clearly new information that the text does not hold. Run it before a reply reaches anyone, and rewrite or drop the sentences it flags. It reads up to 4,096 tokens in one pass, offline, like everything else here: about 2.5 seconds for 2,000 tokens and about 6 seconds for 3,500 on a 6-core server processor.

```text
uv run examples/evidence_check.py --demo
     unsupported 0.06  supported 0.16  not_claim 0.78  It's sweet that the shelter found her near the train station.
FLAG unsupported 0.84  supported 0.05  not_claim 0.11  I remember you said she loves swimming in the lake.
```

**Honestly, it is useful but not yet dependable.** Version 0.2, on real replies to questions it never trained on, catches about 7 in 10 clear inventions (31 of 45) while wrongly flagging about 1 in 23 honest messages. The goal is 9 in 10 caught at 1 in 20 flagged. Version 0.1 caught about half. It only looks for new information: a known fact told wrongly (a changed name or number) is outside what it checks. Give it the whole text the reply was written from; cutting that text short more than doubles the false alarms, and with only a few lines of evidence (under about 100 tokens) it flags nearly everything. It is a Python script rather than a library function, and not yet in the language packages. Part of its training data is private, so retraining from this repository alone gives a different model. See [what it does and what it needs](released/evidence-check-0.2/README.md), [the measurements](reports/evidence-check-v1.md) and [the design](specs/evidence-check.md).

## Author

Made by Carl Free ([@CarlFreeAiEngineer](https://github.com/CarlFreeAiEngineer)), who trains small, specialized language models. Questions, ideas, or want to work together? Carl@DecisionGator.com · [résumé and other work](https://ordinarydata.com/resume/)
