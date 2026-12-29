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
- decision-model
- system-one
datasets:
- freeideas/DecisionGator-yes-no
---

# DecisionGator 0.5.0

Ask a yes/no question about a text in plain English and get a probability back, on your own CPU, with no network. Or give it a list of options and it picks one.

    text:     "Any chance I could come in next Tuesday?"
    question: "Is this person asking for an appointment?"
    answer:   yes

**Try it in your browser first:** https://DecisionGator.com/try.html?s=hf

## Coming from 0.4.1? Set your cutoffs again

Version 0.5.0 (2026-12-29) is right more often: contracts 91% (was 75%), SMS spam 98.6% (was 95.8%), offensive tweets 83.8% (was 79.4%), and it reads 512 tokens at a time, twice as many. **But when it is at least 90% sure of a yes, it is wrong more often than before:** 25 of 105 such yeses on offensive tweets (was 9 of 44), 5 of 188 on our main test (was 2 of 161). Our own rule for a release was "not worse", and this misses it. If your program acts on a cutoff, test it on your own texts and set it again.

## What this is

The ONNX model behind [DecisionGator](https://github.com/CarlFreeAiEngineer/DecisionGator), a library file (.so, .dll, .dylib or WebAssembly) with ready-made calls for Python, Java, JavaScript, C#, C, Rust and Go. Most people should use the library, which bundles this model with its tokenizer and runtime: `is_yes(text, question)`, `is_yes_p(...)` for the probability, `choose(text, question, options)`. This page holds the model for those who want to run it with their own ONNX Runtime.

- Base: `MoritzLaurer/deberta-v3-large-zeroshot-v2.0` (DeBERTa-v3-large, 435M parameters), keeping its entailment head, fine-tuned on the project's published data.
- Stored as 8-bit and 4-bit integers: 578 MB, about 1.5 GB in memory while running. Why plain 8-bit failed and what shipped: https://DecisionGator.com/smaller.html
- Input: text, question and optional criteria together up to 512 tokens (about 380 words). English only.
- Speed, warm median on an M1 Pro, 8 threads: 115 ms for a short input, about 300 ms at 256 tokens (measured with 0.4.1, the same size of model).
- `full/` holds the same weights at full size (float32, `model.safetensors`), for training further or for benchmarks.

## Accuracy, and its limits

438 of 480 held-out yes/no cases right (91.2%), 75 of 80 fresh cases (93.8%), 20 of 20 multiple-choice cases. Those tests are synthetic and machine-written, so here is how it does on text labeled by people:

| Test | 0.4.1 | 0.5.0 | Yeses at 0.9 or more, wrong: 0.4.1 / 0.5.0 |
| --- | ---: | ---: | --- |
| SMS spam (500) | 95.8% | 98.6% | 5 of 77 / 1 of 71 |
| Offensive tweets (500) | 79.4% | 83.8% | 9 of 44 / **25 of 105** |
| Movie reviews (1,066) | 91.4% | 91.2% | 17 of 430 / 16 of 429 |
| Contract questions, short passages (160) | 75.0% | 91.2% | 3 of 28 / 2 of 68 |
| Contract questions, long passages (160) | 69.4% | 90.6% | 2 of 11 / 5 of 68 |
| News topics, pick one of four (300) | 92.0% | 91.3% | |
| Question types, pick one of six (300) | 68.3% | 71.7% | |

[How to pick your own cutoff](https://DecisionGator.com/threshold.html?s=hf). Arithmetic and exact numeric boundaries were 0.4.1's weak spot (70%).

Quantized arithmetic rounds differently on Apple silicon, Intel and WebAssembly, so a borderline case can get a different answer on different machines; confident answers match.

Reports, with the commands to reproduce them: https://github.com/CarlFreeAiEngineer/DecisionGator/blob/main/reports/retrain-human-v5.md

## When it gets one wrong

Most of the data it was trained on is [here on Hugging Face](https://huggingface.co/datasets/freeideas/DecisionGator-yes-no), and all of our own is in the project. Add one line (text, question, right answer) to the training data and retrain, with the open recipe: https://github.com/CarlFreeAiEngineer/DecisionGator/blob/main/WRONG-ANSWER.md

## License

The weights derive from MIT-licensed checkpoints (Microsoft DeBERTa-v3-large, and MoritzLaurer's zero-shot fine-tune of it). The project's code is Apache-2.0. From the base model's card: models without `-c` in the name, which includes this one, "were trained on more data and perform better, but include data with non-commercial licenses. Legal opinions diverge if this training data affects the license of the trained model." The base model was itself trained on tweets and social media posts, among other sets; that holds for 0.4.1 too.

Besides our own CC0 examples, 0.5.0 was trained on public sets labeled by people: Civil Comments (CC0-1.0), PAWS-Wiki (free for any purpose), WANLI (CC BY 4.0), CLINC150 (CC BY 3.0), Banking77 (CC BY 4.0), MASSIVE (CC BY 4.0) and ContractNLI (Koreeda and Manning, 2021, CC BY 4.0). What was taken from each and how it was changed: https://github.com/CarlFreeAiEngineer/DecisionGator/tree/main/data

## Maker

Carl Free, https://github.com/CarlFreeAiEngineer
