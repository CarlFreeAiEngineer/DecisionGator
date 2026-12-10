# Four pull requests: DecisionGator in the public lists of Jev-like decision models

Delete this page when the four pull requests are open; their words then move to `posted/`.

Opened from the CarlFreeAiEngineer account (the owner of the repository), one pull request per list, after the owner's yes. Each list's own rules were read on 2026-12-10 and are followed below. Links go to the GitHub repository, untagged, as the lists ask (GitHub's referrer count shows each list by name).

Honest limit, said in each pull request: DecisionGator does not speak Jev's `/v1/systemone` wire format; it is a library you call, not a server. Two lists (v-modal, hellogumbo) prefer projects that call Jev or copy it faithfully, so they may decline.

## 1. AnotiaWang/awesome-decision-models (774 stars)

Section: Open Models, Community models. Added to both `README.md` and `README_zh.md` (its check fails otherwise).

README.md line:

```markdown
- [DecisionGator](https://github.com/CarlFreeAiEngineer/DecisionGator) - Offline yes/no and pick-one decision model shipped as a single native library (.so, .dll, .dylib) or WebAssembly, with bindings for Python, Java, JavaScript, C#, C, Rust, and Go; 435M-parameter DeBERTa-v3-large with 8-bit and 4-bit weights, returns a probability, no server or network
```

README_zh.md line:

```markdown
- [DecisionGator](https://github.com/CarlFreeAiEngineer/DecisionGator) - 离线的是/否与多选一决策模型，以单个原生库（.so、.dll、.dylib）或 WebAssembly 发布，提供 Python、Java、JavaScript、C#、C、Rust 和 Go 接口；基于 4.35 亿参数的 DeBERTa-v3-large，权重为 8 位与 4 位整数，返回概率，无需服务器或网络
```

Pull request title: `Add DecisionGator (offline decision model as a native library)`

Pull request body:

> DecisionGator is an Apache-2.0 decision model you link into your program instead of calling a server: text plus a yes/no question (or a list of options) in, a probability out, no generated text. It ships as one native library per platform (Linux x64, Windows x64, Apple silicon) and a WebAssembly build, with ready bindings for Python, Java, JavaScript/TypeScript, C#, C, Rust, and Go.
>
> The model is a 435M-parameter DeBERTa-v3-large with a decision head, stored as mixed 8-bit and 4-bit weights (about 580 MB). It does not speak `/v1/systemone`; it is a function call. On its own held-out test set (480 machine-written cases, not human-reviewed) it gets 90.6% right; the method and numbers are in `reports/accuracy-v4.1.md`.
>
> Why it may interest readers of this list: most open decision models are Python packages or servers; this one is a library file usable from languages that cannot add a Python service. It can be tried in the browser, on the reader's own CPU: https://DecisionGator.com/try.html
>
> I made it.

## 2. v-modal/awesome-jev-tools (537 stars)

Section: Calibration & Research, next to the other "Open alternative" entries (Laya, Verdict).

```markdown
- [DecisionGator](https://github.com/CarlFreeAiEngineer/DecisionGator) - Open alternative: Jev-like yes/no and pick-one decisions as an offline native library (.so, .dll, .dylib, WebAssembly) callable from Python, Java, JavaScript, C#, C, Rust and Go, returning a probability with no server; 90.6% on its own 480 held-out synthetic cases.
```

Pull request title: `Add DecisionGator (open alternative, offline native library)`

Pull request body:

> An Apache-2.0, Jev-like decision model shipped as a library rather than an API: text plus a yes/no question, or a list of options, in; a probability out. It does not call Jev and does not speak `/v1/systemone`, so it fits only as an open alternative, like Laya and Verdict here. Runnable checks: the examples in `EXAMPLE_USAGE.md` and the browser demo at https://DecisionGator.com/try.html. The 90.6% figure comes from `reports/accuracy-v4.1.md` (machine-written, held-out tests). I made it, with AI help for parts of the code.

## 3. hellogumbo/awesome-jev (231 stars)

One object added to `data/projects.json` only, then `npm run validate`.

```json
{
  "name": "DecisionGator",
  "repo": "CarlFreeAiEngineer/DecisionGator",
  "site": "https://DecisionGator.com/",
  "description": "Jev-like yes/no and pick-one decisions as an offline native library (.so, .dll, .dylib, WebAssembly) you call from Python, Java, JavaScript, C#, C, Rust or Go; returns a probability, no server, no network.",
  "category": "<the id closest to SDKs or local runtimes, read from the file's categories array>",
  "language": "Python",
  "stars": 0,
  "added": "<the day the pull request is opened>"
}
```

Pull request title: `Add DecisionGator`

Pull request body:

> Open, Jev-like decision model shipped as a native library instead of a server: one function call, a probability back. Not wire-compatible with `/v1/systemone`. Try it in the browser: https://DecisionGator.com/try.html. I made it.

## 4. andyrewlee/awesome-system-one (83 stars)

Section: Models, Open weights, in alphabetical order.

```markdown
- [DecisionGator](https://github.com/CarlFreeAiEngineer/DecisionGator) - DeBERTa-v3-large decision head shipped as one offline native library with bindings for seven languages, so Java, C#, Go and Node programs get yes/no and pick-one decisions with no Python, server or network.
```

Pull request title: `Add DecisionGator`

Pull request body:

> What sets it apart: most open-weight entries are Python packages or servers; this one is a library file you link into a program in Java, C#, Go, Rust, C or Node. It does not implement the `/v1/systemone` request shape. Evidence: `reports/accuracy-v4.1.md` (90.6% on 480 machine-written held-out cases; method in the report) and a browser demo at https://DecisionGator.com/try.html. I made it.
