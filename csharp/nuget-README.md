# DecisionGator

Your software probably needs this.

Your user types, "Any chance I could come in next Tuesday?" Your program needs one bit out of that: is this person asking for an appointment? The usual price is an API key, a bill, your user's words on someone else's server, and a prompt that begs for valid JSON.

```
dotnet add package DecisionGator
```

```csharp
using DecisionGator;

if (Decisions.IsYes("Any chance I could come in next Tuesday?", "Is this person asking for an appointment?"))
    ShowAvailableTimes();

var teams = new[] { "billing", "technical support", "sales" };
var team = teams[Decisions.Choose("My card was charged twice for last month's invoice.", "Which team should handle this message?", teams)]; // "billing"
```

A small model inside an ordinary library answers on your own processor. It gives you a bool, a probability or an index, never a paragraph to parse. No account, no API key, no bill per call, no Python beside your program.

[Try it in your browser first](https://DecisionGator.com/try.html?s=nuget): nothing you type leaves the page.

## Know this first

- **The first question downloads the model once: 578 MB**, from DecisionGator.com, checked against its SHA-256 and kept in your cache folder. After that it needs no network. Your text is never sent anywhere. To fetch it ahead of time, for an installer or a Docker image, call `await Bundle.PrepareAsync();`.
- **It runs on** .NET 8 or newer, on Windows x64 (with the Microsoft Visual C++ 2015-2022 Redistributable), Linux x64 with glibc 2.34 or newer (not Alpine), and Apple silicon Macs (macOS 14 or newer). It holds about 1.5 GB of memory.
- **It is not always right.** 438 of 480 of our own yes/no test questions (91.2%); on public human-labeled texts, 98.6% on SMS spam, 91.2% on movie reviews, 83.8% on offensive tweets and 91% on questions about contracts. [Pick your cutoff on your own texts](https://DecisionGator.com/threshold.html?s=nuget).
- **"90% sure" is wrong more often than in 0.4.1.** 0.5 is right more often, but it is also sure more often: of its yeses at 0.9 or more, 25 of 105 offensive tweets were wrong (0.4.1: 9 of 44) and 5 of 188 in our main test (2 of 161). If your program acts on a cutoff, test it on your own texts and set it again before you upgrade. [What changed](https://github.com/CarlFreeAiEngineer/DecisionGator/releases/tag/v0.5.0).
- **It reads up to 512 tokens at a time** (0.4.1: 256), about 380 words, question included, in English. Longer text gets an error, never a silent cut.
- **It takes** roughly 0.1 to 0.3 seconds per question on an Apple M1 Pro, after a slower first call. `Choose` reads the text once per option. Calls are safe from any thread and run one at a time.

When it gets one wrong, you can add the example and retrain it: the training data and recipes are open.

## The calls

| Call | Answers with |
| --- | --- |
| `Decisions.IsYes(text, question, criteria, threshold)` | `true` or `false`; the threshold is 0.5 unless you set it |
| `Decisions.IsYesP(text, question, criteria)` | the probability of yes, 0 to 1 |
| `Decisions.Choose(text, question, options, criteria, threshold)` | the index of the best option, or -1 below the threshold |
| `Decisions.ChooseP(text, question, options, criteria)` | every option as `Choice(Index, P)`, best first |

`criteria` is optional: `new Criteria("what counts as yes", "what counts as no")`. A failure throws `DecisionGatorException`; it is never returned as `false`.

The native files go in a `decisiongator` folder beside your program, for all three platforms (about 125 MB) or only the one you publish for, when you give a runtime: `dotnet publish -r win-x64`.

`DECISIONGATOR_CACHE` moves the cache folder. `DECISIONGATOR_NO_DOWNLOAD=1` forbids the download, so a missing model is an error.

Python, Java, Node.js, C, Rust, Go and the in-browser version are in [the repository](https://github.com/CarlFreeAiEngineer/DecisionGator). Apache-2.0; the licenses of what is inside are in the package's `notices` folder.
