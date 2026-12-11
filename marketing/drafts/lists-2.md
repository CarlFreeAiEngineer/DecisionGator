# Three more list pull requests: the exact words

Delete this page when the three pull requests are open (move the words to `posted/`) or the owner says no.

From the CarlFreeAiEngineer account, as the four on 2026-12-10. Each list's rules were read on 2026-12-11; none asks for a star count or a package registry. All three are doubtful: each adds a project only if its reviewers see it as in scope. One project per pull request, as each list asks.

## 1. keon/awesome-nlp (19.2k stars), section "Text Classification and Sentiment Analysis", last line

Rule: "Submissions are accepted when they advance or evaluate a core NLP task or capability"; a library needs a commit in the last 24 months.

```
- [DecisionGator](https://github.com/CarlFreeAiEngineer/DecisionGator) - zero-shot yes/no and pick-one text classification from a plain-English question, offline on CPU, as a library for Python, Java, JavaScript, C#, C, Rust and Go.
```

Title: `Add DecisionGator to Text Classification`

Body:

```
DecisionGator classifies a text by a plain-English question ("Is this person asking for an appointment?") and returns a probability, or picks one label from a list you give it. It is DeBERTa-v3-large (435M) fine-tuned with an entailment head, quantized to 8-bit and 4-bit, and runs offline on CPU from a library file. Training data, recipes and held-out accuracy reports are open (Apache-2.0 code, MIT weights). Its tests are machine-written, not a human-reviewed benchmark: 90.6% on 480 held-out cases.

I am the maker.
```

## 2. mbasso/awesome-wasm (9.7k stars), section "Projects > AI", after Voy

Rules: a useful list, "every item has a good succinct description", one suggestion per pull request.

```
- [DecisionGator - Yes/no questions about text, answered by a 435M-parameter model running in the browser with WebAssembly](https://github.com/CarlFreeAiEngineer/DecisionGator)
```

Title: `Add DecisionGator to Projects > AI`

Body:

```
DecisionGator answers yes/no and pick-one questions about English text with a small model that runs in the browser through ONNX Runtime Web (WebAssembly, threaded when the page is cross-origin isolated). Nothing leaves the page. Try it: https://DecisionGator.com/try.html (the first Run downloads 572 MB once; the browser keeps it).

Repository: https://github.com/CarlFreeAiEngineer/DecisionGator. I am the maker.
```

## 3. akullpp/awesome-java (49.8k stars), `README_SOURCE.md`, section "Natural Language Processing", in alphabetical order (after "DKPro")

Rules: Java must be "a primary API, runtime, implementation target or substantial first-class integration"; "Self-promotion is reviewed carefully but is welcome when the project meets the same criteria."

```
- [DecisionGator](https://github.com/CarlFreeAiEngineer/DecisionGator) - Answers yes/no and pick-one questions about English text with a small local model in a native library, through a Java API.
```

Title: `Add DecisionGator to Natural Language Processing`

Body:

```
DecisionGator is a small text model in a native library with a Java API (a jar per platform, Linux x64, Windows x64 and Apple silicon): `isYes(text, question)` returns a boolean, `isYesP` a probability, `choose` picks one option. It runs offline on CPU, with no service beside the program. Apache-2.0. Java example: https://github.com/CarlFreeAiEngineer/DecisionGator/blob/main/EXAMPLE_USAGE.md

I am the maker.
```

## Not asked, and why

- josephmisiti/awesome-machine-learning (75k stars): since April 2026 it merges only after the contributor emails the maintainer "to prove you're human". That email is the owner's alone to write, after a pull request is open.
- awesome-go, awesome-rust, awesome-nodejs, awesome-selfhosted-ai: blocked by star counts (50 to 500), package registries or project age.
