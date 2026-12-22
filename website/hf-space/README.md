---
title: DecisionGator
emoji: 🐊
colorFrom: green
colorTo: yellow
sdk: static
app_file: index.html
pinned: false
license: apache-2.0
short_description: Yes/no questions about text, in your browser
models:
- freeideas/DecisionGator
tags:
- zero-shot-classification
- text-classification
- webassembly
- offline
custom_headers:
  cross-origin-embedder-policy: require-corp
  cross-origin-opener-policy: same-origin
  cross-origin-resource-policy: cross-origin
---

# DecisionGator in your browser

A customer writes: "Any chance I could come in next Tuesday?" Your program needs one bit out of that: is this a booking request, yes or no? The usual way to get it is to send the customer's words to someone else's server, then beg for valid JSON.

This page asks the question on your own processor instead. Press Run and it downloads the model (about 580 MB); after that nothing you type leaves the page. Change the text, change the question, and see where it is right and where it is wrong.

It is the WebAssembly build of [DecisionGator](https://github.com/CarlFreeAiEngineer/DecisionGator) 0.4.1, a library file you call from Python, Java, JavaScript, C#, C, Rust or Go. Free, Apache-2.0, open training data.

**Where it is weak:** 90.6% on 480 held-out yes/no cases that are synthetic and machine-written. On public, human-labeled text: 95.8% on SMS spam, 91.2% on movie reviews, 79.4% on offensive tweets. Arithmetic and exact number limits are its worst family (70%). English only, up to 256 tokens. A decision takes seconds in a browser and about 0.1 to 0.3 seconds from the native library on a laptop.

Model: [freeideas/DecisionGator](https://huggingface.co/freeideas/DecisionGator). Site: [DecisionGator.com](https://DecisionGator.com/?s=hf-space).
