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
- yes-no
- offline
- decision-model
---

# DecisionGator 0.5 preview: not a release

The released model is on the [main branch](https://huggingface.co/freeideas/DecisionGator). This one was trained further, on contracts and on text labeled by people, and reads up to 512 tokens instead of 256. The story: https://DecisionGator.com/contracts.html?s=hf-preview

| Test | 0.4.1 | This preview |
| --- | ---: | ---: |
| Contract questions, short passages (160) | 75.0% | 91.9% |
| Contract questions, long passages (160) | 69.4% | 91.2% |
| Main test, machine-written (480) | 90.6% | 92.3% |
| SMS spam, labeled by people (500) | 95.8% | 98.8% |
| Offensive tweets, labeled by people (500) | 79.4% | 82.0% |
| Movie reviews, labeled by people (1,066) | 91.5% | **90.3%** |
| Question types, pick one of six (300) | 68.3% | **67.0%** |

**Why it is not the release:** our rule, written before training, was that nothing may get worse, and movie reviews did, by about one in a hundred. That may be luck (p = 0.11). The contracts in the test were new to it, but the kinds of question were ones it had practiced. All numbers and the recipe: https://github.com/CarlFreeAiEngineer/DecisionGator/blob/main/reports/retrain-human-v5.md

## Use it

Put `model.onnx`, `tokenizer.json` and `manifest.json` in place of those in your DecisionGator bundle folder (for the Python package, its `_bundle` folder), and keep the old ones to go back. Run on Linux x64 only so far: the scores above were measured on a GPU, and in the released Linux library 49 of the contract questions gave the same answers but one, a borderline case (0.68 against 0.32); half of them differed by less than 0.002. On a 6-core server processor a short passage took 2.5 seconds and a long one 6. The browser version stores its model differently and cannot take these files.

## Training data and license

The weights derive from MIT-licensed checkpoints (Microsoft DeBERTa-v3-large, and MoritzLaurer's zero-shot fine-tune of it). From that model's card: models without `-c` in the name, which includes this one, "were trained on more data and perform better, but include data with non-commercial licenses. Legal opinions diverge if this training data affects the license of the trained model."

Besides our own CC0 examples, this preview was trained on public sets labeled by people: Civil Comments (CC0-1.0), Measuring Hate Speech (Kennedy and others, CC BY 4.0), PAWS-Wiki, WANLI (CC BY 4.0), CLINC150 (CC BY 3.0), Banking77 (CC BY 4.0), MASSIVE (CC BY 4.0) and ContractNLI (Koreeda and Manning, 2021, CC BY 4.0). What was taken from each and how it was changed: https://github.com/CarlFreeAiEngineer/DecisionGator/tree/main/data

## Maker

Carl Free, https://github.com/CarlFreeAiEngineer
