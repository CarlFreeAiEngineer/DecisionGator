Posted 2026-12-14 about 07:25 Irish time by the agent from u/DecisionGator in r/SideProject only (owner's yes, request 7), body exactly as below with code `r-sideproject`: https://www.reddit.com/r/SideProject/comments/1ykg97f/ . Reddit's site-wide filter removed it at once (`removed_by_category: reddit`). The r/coolgithubprojects post is held until the account has some history, so it is not taken for spam.

Place: Reddit, from DecisionGator's own account u/DecisionGator (made 2026-12-13), one text post in each of two communities whose rules allow a maker's own project and AI-assisted text ([reddit.md](../reddit.md)): r/SideProject (938K members, link code `r-sideproject`) and r/coolgithubprojects (147K, link code `r-coolgithub`, "AI is Allowed", disclose that it is yours). Same body in both, each with its own code in the try-page link. The bigger developer communities (r/LocalLLaMA, r/csharp, r/golang, r/opensource, r/java) remove AI-written posts, so they are not asked for.

Title in r/SideProject (its sidebar asks for "[Project name] - [Short description]"): DecisionGator - your code needs one bit from a customer's sentence, and the usual price is an API key, a privacy review and a prompt begging for valid JSON. So it is a library call now.

Title in r/coolgithubprojects: Your code needs one bit from a customer's sentence. The usual way to get it: an API key, a privacy review, and a prompt that ends "Please. I have a family. Just valid JSON." So we made it a library call.

Body:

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

- The tests are synthetic and machine-written; there is no human-reviewed benchmark yet.
- Arithmetic and exact number limits ("is the total over $500?") are its worst family, about 70%. Use code for those.
- English only. About 600 MB per platform and 1.5 GB of memory while running.
- Not on PyPI or npm yet: you clone the repo and run one fetch script.
- About 0.1 to 0.3 s per call natively on a laptop CPU; 4 to 6 s in a browser.

When it gets one wrong, the training data and recipes are open: add examples, retrain, ship your own file.

Try it on your own sentence, on your own CPU, nothing leaves the page: https://DecisionGator.com/try.html?s=<code>

The question I would like argued: should a yes/no decision about text be a call to a big hosted model, or an ordinary library? The hosted model is more accurate on hard cases and costs a fraction of a cent. I think a decision your program makes a million times a day should not depend on someone else's server, prices or privacy terms. Where do you draw the line?

Disclosure: this is the project's own account; Carl Free made it. Code Apache-2.0, repo https://github.com/CarlFreeAiEngineer/DecisionGator
