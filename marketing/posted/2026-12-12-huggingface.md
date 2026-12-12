# Hugging Face model page: what would go up, and the card

Live 2026-12-12 at https://huggingface.co/freeideas/DecisionGator, uploaded by the agent with the freeideas token after the owner's yes (request 4); commit f282f6e. The card went up word for word. Files: `model.onnx` and `tokenizer.json` from `https://DecisionGator.com/files/0.4.1/linux-x64/` (their SHA-256 matched `manifest.json`), `manifest.json`, and every file in `notices/` under `notices/`. Link code on the card: `hf`.

**Where:** a new model repository `freeideas/DecisionGator` under the owner's existing Hugging Face account `freeideas` (its token is in the credential store). No new account. If he prefers a separate `DecisionGator` organization, that is one more step on his account.

**What goes up:** the 0.4.1 Linux x64 `model.onnx` (578 MB) and `tokenizer.json` (8.6 MB) as they are served at `https://DecisionGator.com/files/0.4.1/linux-x64/`, `manifest.json`, and the license notices from `notices/`. No new weights; nothing retrained.

**Why:** Hugging Face is where people look for models; its search, its "text-classification" and "zero-shot-classification" listings and its download counter are free. Its servers are also faster than our web host, so the try page could later fetch the weights from there.

**Counted by:** the model page's download count, and visits to DecisionGator.com with `?s=hf`.

## The card (README.md of the model repository), word for word

```markdown
---
license: mit
language:
- en
library_name: onnx
pipeline_tag: zero-shot-classification
base_model: MoritzLaurer/deberta-v3-large-zeroshot-v2.0
tags:
- onnx
- quantized
- text-classification
- yes-no
- offline
---

# DecisionGator 0.4.1

Ask a yes/no question about a text in plain English and get a probability back, on your own CPU, with no network. Or give it a list of options and it picks one.

    text:     "Any chance I could come in next Tuesday?"
    question: "Is this person asking for an appointment?"
    answer:   yes

**Try it in your browser first:** https://DecisionGator.com/try.html?s=hf

## What this is

The ONNX model behind [DecisionGator](https://github.com/CarlFreeAiEngineer/DecisionGator), a library file (.so, .dll, .dylib or WebAssembly) with ready-made calls for Python, Java, JavaScript, C#, C, Rust and Go. Most people should use the library, which bundles this model with its tokenizer and runtime: `is_yes(text, question)`, `is_yes_p(...)` for the probability, `choose(text, question, options)`. This page holds the model for those who want to run it with their own ONNX Runtime.

- Base: `MoritzLaurer/deberta-v3-large-zeroshot-v2.0` (DeBERTa-v3-large, 435M parameters), keeping its entailment head, fine-tuned on the project's published data.
- Stored as 8-bit and 4-bit integers: 578 MB, about 1.5 GB in memory while running. Why plain 8-bit failed and what shipped: https://DecisionGator.com/smaller.html
- Input: text, question and optional criteria together up to 256 tokens (about 200 words). English only.
- Speed, warm median on an M1 Pro, 8 threads: 115 ms for a short input, about 300 ms at 256 tokens.

## Accuracy, and its limits

435 of 480 held-out yes/no cases right (90.6%), 74 of 80 fresh cases (92.5%), 18 of 20 multiple-choice cases. Arithmetic and exact numeric boundaries are the weak spot (70%). All test data is synthetic and machine-written: there is no independent, human-reviewed benchmark yet. Quantized arithmetic rounds differently on Apple silicon, Intel and WebAssembly, so a borderline case can get a different answer on different machines; confident answers match.

Reports, with the commands to reproduce them: https://github.com/CarlFreeAiEngineer/DecisionGator/blob/main/reports/accuracy-v4.1.md

## When it gets one wrong

Add one line (text, question, right answer) to the training data and retrain, with the open recipe: https://github.com/CarlFreeAiEngineer/DecisionGator/blob/main/WRONG-ANSWER.md

## License

The weights derive from MIT-licensed checkpoints (Microsoft DeBERTa-v3-large, and MoritzLaurer's zero-shot fine-tune of it). The project's code is Apache-2.0. From the base model's card: models without `-c` in the name, which includes this one, "were trained on more data and perform better, but include data with non-commercial licenses. Legal opinions diverge if this training data affects the license of the trained model." DecisionGator's own added training data is synthetic and CC0.

## Maker

Carl Free, https://github.com/CarlFreeAiEngineer
```
