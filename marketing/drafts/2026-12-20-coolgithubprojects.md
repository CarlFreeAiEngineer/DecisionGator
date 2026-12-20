A customer writes: "Any chance I could come in next Tuesday?"

Your program needs exactly one bit out of that. Is this a booking request, yes or no?

The going answer is a large language model on someone else's server. So you get an API key. You send the customer's words, possibly private, to a company they have never heard of. You pay per call. Then you write a prompt that asks for JSON, and asks again, in capitals, and adds "no Markdown, no code fences, do not say Certainly", and one day it says "Certainly!" anyway and your parser falls over at 3 a.m.

The other answer is to run a model yourself: Ollama or llama.cpp beside your app, a second runtime to install, watch and update. For one bit.

We wanted the thing programmers had in the 1990s: a library file and a function call. So DecisionGator is that. A .so / .dll / .dylib (and a WebAssembly build) with a small trained model inside:

    is_yes("Any chance I could come in next Tuesday?",
           "Is this person asking for an appointment?")   # True

    choose(message, "Which team should handle this?", ["support", "billing", "sales"])

No network, no key, no bill, nothing to talk to. It returns a boolean or an index, with a probability. Python, Java, TypeScript/JavaScript, C#, C, Rust and Go call the same file.

The part that nearly sank it: the model (DeBERTa-v3-large, 435M parameters) was 872 MB. Plain 8-bit quantization got it small and dropped accuracy to 56%, which is a coin toss with extra steps. Mixing 4-bit and 8-bit by layer brought it to 578 MB at 90.6% (435 of 480 held-out yes/no cases), against 92.3% uncompressed.

The weak spots, before you find them:

- Those 480 tests are synthetic and machine-written. On public, human-labeled data it is weaker: 95.8% on SMS spam, 91.2% on movie reviews, 79.4% on offensive tweets. We're retraining it on real data now.
- Arithmetic and exact number limits ("is the total over $500?") are its worst family, about 70%. Use code for those.
- English only. About 600 MB per platform and 1.5 GB of memory while running.
- Not on PyPI or npm yet. Python installs in one line from the site (pip install with the wheel's address); the other languages need a clone and one fetch script.
- About 0.1 to 0.3 s per call natively on a laptop CPU; 4 to 6 s in a browser.

When it gets one wrong, the training data and recipes are open: add examples, retrain, ship your own file.

Try it on your own sentence, on your own CPU, nothing leaves the page: https://DecisionGator.com/try.html?s=r-coolgithub

The question I would like argued: should a yes/no decision about text be a call to a big hosted model, or an ordinary library? The hosted model is more accurate on hard cases and costs a fraction of a cent. I think a decision your program makes a million times a day should not depend on someone else's server, prices or privacy terms. Where do you draw the line?

Disclosure: this is the project's own account; Carl Free made it. Free and open source (Apache-2.0), nothing for sale.

AI disclosure: an AI assistant drafted this post, and AI coding agents helped write and test the code. The model is DeBERTa-v3-large fine-tuned on training data that is open in the repo (much of it machine-written).
