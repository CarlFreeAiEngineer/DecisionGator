# Plain 8-bit broke the model: how DecisionGator went from 872 MB to 578 MB

By Carl Free, the maker of DecisionGator. Version 0.4.1, measured 2026-09-23. Every number here is from the project's own reports, linked at the end.

DecisionGator is a small AI model inside a library file: you give it some text and a yes/no question, and it answers on your own CPU, with no network. Version 0.4.0 worked, but its download was 872 MB and a running program held 5.2 GB of memory. Version 0.4.1 is the same model, not retrained, stored as 8-bit and 4-bit integers: 578 MB to download, about 1.5 GB in memory, faster on every native platform, and still above 90% on the held-out tests.

The obvious way there failed first.

## Plain 8-bit everywhere: 92% fell to 56%

The usual first step is 8-bit dynamic quantization of every layer. On the main held-out test (480 cases) it took accuracy from 92.3% to 55.8%, close to a coin toss on yes/no questions. The file also got bigger (1,036 MB), because the float16 weights it started from were already half size.

| Version | Main test, 480 | File |
| --- | ---: | ---: |
| 0.4.0 as shipped, float16 storage | 92.3% | 872 MB |
| Every layer 8-bit | 55.8% | 1,036 MB |
| 8-bit, feed-forward output of layers 6-17 kept float | 90.8% | 1,191 MB |
| Same, word table also 8-bit | 91.7% | 797 MB |
| Every layer 4-bit in blocks of 32 | 91.2% | 482 MB |
| 8-bit, with layers 6-17 and the word table 4-bit (the mix) | 91.5% | 578 MB |

## Finding the layers that break

Quantizing one kind of layer at a time showed that only one kind breaks: the feed-forward output layers, and only in the middle of the network, layers 6 to 17. Quantizing layers 12 to 17 alone dropped validation accuracy from 96.9% to 67.5%.

The reason: the inputs to those layers contain a few very large values. Dynamic 8-bit quantization uses one scale for a whole row of activations, so the few large values set the scale and everything else rounds to nothing. 4-bit weights in blocks of 32, with the activations scaled block by block, cope with it.

## The mix that shipped

Feed-forward output layers 6 to 17 and the word-embedding table use 4-bit weights in blocks of 32 (ONNX Runtime `MatMulNBits` and `GatherBlockQuantized`). Every other weight multiplication uses 8-bit weights with per-channel scales (`MatMulInteger`), in a 7-bit range, which avoids an overflow in older Intel processors' 8-bit instructions.

With the 7-bit range and a refitted calibration temperature, the released 0.4.1 scores 90.6% on the main test (0.4.0: 92.3%), 92.5% on a fresh test of 80 (unchanged) and 94.2% on the original test of 52 (unchanged).

## What it bought

- Download: 872 MB to 578 MB.
- Memory while running: 5.2 GB to 1.45 GB (the old model's ONNX Runtime kept a float32 copy of every float16 weight).
- Speed, warm median per call on an M1 Pro with 8 threads: 115 ms for a short input and about 300 ms at 256 tokens, against 121 and 322 ms before.
- On an Intel i7-10750H with 6 threads, short inputs take about half as long as before.

## What it cost

- Platforms no longer agree exactly. Float models gave the same probabilities everywhere to within 0.0001. Quantized arithmetic rounds differently on Apple silicon, Intel and WebAssembly. Over all 612 held-out cases, the Mac and an Intel Linux machine gave different answers on 9 (1.5%), all cases the model was unsure about. The release checks now allow a probability difference up to 0.25 and at most 5% changed decisions.
- Single-threaded browsers got about 20% slower, because WebAssembly lacks fast 8-bit kernels. A cross-origin-isolated page, which can use threads, more than wins it back.

## The weak spots, said plainly

- The tests are machine-written, not reviewed by people. 90.6% on them is not an independent benchmark.
- 578 MB is still a lot for a yes/no answer. Accuracy was chosen over size.

## See it answer

[Try it in your browser](https://DecisionGator.com/try.html): change the text or the question, press Run, and it answers on your own computer. The first Run downloads the model once.

Sources: [the quantization report](https://github.com/CarlFreeAiEngineer/DecisionGator/blob/main/reports/quantization/README.md) and [the 0.4.1 accuracy report](https://github.com/CarlFreeAiEngineer/DecisionGator/blob/main/reports/accuracy-v4.1.md), with the commands to reproduce every number.
