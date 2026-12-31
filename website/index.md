# DecisionGator

Plain facts for AI assistants: https://DecisionGator.com/facts.md

DG-0.5.0 | Yes/no decision component | Apache-2.0 | Offline

AI should be a part. Not a partner.

DecisionGator: an offline library that answers yes/no questions about text. One function call, any language, no API key.

Ship the smart feature this week. No API key, no budget meeting, nobody else's server reading your users' words.

text: Any chance I could come in next Tuesday?

question: Is this person asking for an appointment?

returns: True (p = 0.9747)

Recorded from version 0.5.0 on 2026-12-30. Press Run to check it yourself.

[Run it live on your machine](https://DecisionGator.com/try.html)

About 600 MB, for a desktop browser. Nothing you type leaves the page.

The problem

## You're building an application.

A user types, *"Any chance I could come in next Tuesday?"* Your software needs to make one simple decision: is this person asking for an appointment?

Do you really have to get an API key, ship their POTENTIALLY PRIVATE text across the internet to a company they've never heard of, and pay for an API call just to answer that? And then spend your afternoon BEGGING for JSON?

```text
Is this user asking for an appointment?

Please return ONLY valid JSON: {"appointment_requested": true}
An actual boolean, not the string "false".
No explanation. No Markdown. No code fences.
Do not say "Certainly!"; just skip to the JSON.

Please. I have a family. Just valid JSON... I'm begging you.
```

![A developer on their knees begs a smug AI robot holding a coffee mug: Please. Just valid JSON.](https://DecisionGator.com/begging.jpg)

You're thinking: "I wish I could just load a normal library and call a normal function."

## Now you can.

```text
from decisiongator import is_yes, choose

is_yes("Any chance I could come in next Tuesday?",
       "Is this person asking for an appointment?")   # True

teams = ["support", "billing", "sales"]
teams[choose("Any chance I could get a discount if we buy 50 licenses?",
             "Which team should handle this message?", teams)]   # "sales"
```

A library, some arguments, a return value. The same way your grandfather used software components.

Pinout

## The whole interface.

- **is_yes** (text, question, criteria=None, *, threshold=0.5) -> bool
- **is_yes_p** (text, question, criteria=None) -> float
- **choose** (text, question, options, criteria=None, *, threshold=0.0) -> int | None
- **choose_p** (text, question, options, criteria=None) -> [(index, p)]

That's it. That's the whole product. The same names in Python, Java, JavaScript, C#, C, Rust and Go. Errors are raised, never disguised as "no".

A software component. Not an AI.

## Text goes in. A boolean comes out.

No Ollama. No llama.cpp. No TensorFlow. No agent harness. No network! Just a software component.

**It's like a regex library.** Every language has one. You hand it a pattern and some text, and you get back a boolean. Nobody runs a regex server, and nobody has a regex API key. DecisionGator is the same kind of thing, except the pattern is a question in plain English. Reach for it on the day the regex stops working. Which, for human language input, is TODAY.

**The silent half of the brain.** Language models are the talking half. DecisionGator is the other half: it reads, decides, points at yes or no or one of your options, and says nothing else.

Ratings and limits | version 0.5.0 | measured 2026-12-29

## The weak spots first.

- **Accuracy** 438 of 480 held-out yes/no cases right (91.2%); 20 of 20 multiple-choice. On public human-labeled data: SMS spam 98.6%, movie reviews 91.2%, offensive tweets 83.8% (the first two may overlap the base model's training), questions about contracts 91%; picking 1 of several (300 each): news topics 91.3%, question types 71.7%. When it is 90% sure it can still be wrong: 25 of 105 such yeses on offensive tweets, so test your cutoff on your own texts. Weakest: arithmetic and exact numeric boundaries (70% in 0.4.1).
- **Speed** About 115 ms (short input) to 300 ms (256 tokens) per call after the first, M1 Pro, native (measured with 0.4.1, the same size of model). About 150 to 400 ms in a browser. The first call loads the model and is slow.
- **Size** About 620 MB on disk, about 580 MB in the browser, about 1.5 GB of memory while running.
- **Limits** English only. 512 tokens of input per call (about 380 words). Apple silicon Macs, Windows x64, Linux x64, desktop browsers. On npm, and for C# from our own site; not yet in the other package registries. Phones untested.
- **License** Apache-2.0 code; weights derived from MIT-licensed DeBERTa-v3-large.

The argument

## Isn't an LLM API cheaper and better?

Yes, probably, for a lot of jobs. A call costs a fraction of a cent, the big models are more accurate on hard cases, they get better every month without you lifting a finger, and your time costs more than the bill.

But a decision your program makes a million times a day is a DEPENDENCY. On their prices, their terms, their servers and their mood. Cheaper is not the same as yours. Nobody runs a regex server.

**91.2% on tests you wrote yourselves?** Fair. Send us a real case it gets wrong. That is literally how it gets better. 🐊

Ordering information

## Put it in your program today.

```text
pip install https://DecisionGator.com/files/0.5.0/python/decisiongator-0.5.0-py3-none-macosx_14_0_arm64.whl
```

One command, for Python on an Apple silicon Mac (about 500 MB; `uv add` takes the same address). Linux x64: end it in `linux_x86_64.whl`. Windows x64: `win_amd64.whl`. Node.js: `npm install decisiongator`. For Java, C#, C, Rust, Go or the browser: [see the README](https://github.com/CarlFreeAiEngineer/DecisionGator#readme). Every fact on one page: [Facts](https://DecisionGator.com/facts.html).

[Run it live on your machine](https://DecisionGator.com/try.html) [Star it on GitHub](https://github.com/CarlFreeAiEngineer/DecisionGator)

The maker

Made by Carl Free, who trains small, specialized language models. Shrinking this model from 872 MB to 578 MB without losing its accuracy was the fun part. Hiring an AI engineer? [See my work](https://freeideas.com/resume/). [GitHub](https://github.com/CarlFreeAiEngineer) · [Carl@DecisionGator.com](mailto:Carl@DecisionGator.com)

DecisionGator is a project of [Ordinary Data](https://ordinarydata.com/). The name means what it says: a gate that your software's decisions pass through, one boolean at a time.

[News](https://DecisionGator.com/news/) · [Facts](https://DecisionGator.com/facts.html) · [Try it in your browser](https://DecisionGator.com/try.html)

The 3D drawing uses [three.js](https://threejs.org/) (MIT), served from this site. Nothing on this page comes from, or goes to, anyone else's server.
