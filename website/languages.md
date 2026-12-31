# Sort text in Java, C# or Go without adding Python or an API

*Ask a plain-English question about a piece of text and get back a boolean, from the language your program is already written in. Carl Free, 2026-12-12.*

Most tools that answer questions about text are Python first. If your program is Java, C#, Go or Node.js, using them means one of three things: a Python service running beside your program, a GPU box, or sending your customers' words to someone else's API and paying per call.

DecisionGator is a library file (`.dll` on Windows, `.so` on Linux, `.dylib` on a Mac) with a small model inside. Your program calls it like any other library. It answers on the computer's own processor: no network, no account, no API key, no bill per call. Your customers' words never leave your machine.

## The same question in four languages

Every example below asks the same thing about the same support ticket, and every one prints `urgent: true` and `p_yes = 0.944` (numbers can differ slightly between computers). They are cut from the runnable programs in [examples/](https://github.com/CarlFreeAiEngineer/DecisionGator/tree/main/examples).

Java 17+:

```java
import org.decisiongator.Decisions;

String ticket = "Our whole warehouse can't print shipping labels and trucks leave in an hour.";
String question = "Is the customer describing an urgent problem?";
System.out.println("urgent: " + Decisions.isYes(ticket, question));
System.out.printf("p_yes = %.3f%n", Decisions.isYesP(ticket, question));
```

C# (.NET 8+), after `curl -O https://DecisionGator.com/nuget/nuget.config`, then `dotnet add package DecisionGator`:

```csharp
using DecisionGator;

var ticket = "Our whole warehouse can't print shipping labels and trucks leave in an hour.";
var question = "Is the customer describing an urgent problem?";
Console.WriteLine($"urgent: {Decisions.IsYes(ticket, question).ToString().ToLower()}");
Console.WriteLine($"p_yes = {Decisions.IsYesP(ticket, question):F3}");
```

Already using Microsoft's `IDecisionClient`, the interface for decision models that came to .NET in December 2026? [Our adapter](https://github.com/CarlFreeAiEngineer/DecisionGator/tree/main/csharp/DecisionGator.Extensions.AI) puts DecisionGator behind it: `new DecisionGatorClient()` instead of a client that calls a server. Yes/no and choice questions about text, no scores and no images.

Go, through the C interface (cgo); the example carries a short wrapper you can copy:

```go
ticket := "Our whole warehouse can't print shipping labels and trucks leave in an hour."
question := "Is the customer describing an urgent problem?"
urgent, err := IsYes(ticket, question, nil, 0.5)
if err != nil { log.Fatal(err) }
fmt.Println("urgent:", urgent)
```

Node.js 20+, after `npm install decisiongator`:

```js
import { isYes, isYesP } from 'decisiongator';

const ticket = "Our whole warehouse can't print shipping labels and trucks leave in an hour.";
const question = 'Is the customer describing an urgent problem?';
console.log('urgent:', await isYes(ticket, question));
console.log(`p_yes = ${(await isYesP(ticket, question)).toFixed(3)}`);
```

Python, Rust and C work the same way. Each language can also pick one option from a list ("Which team should handle this message?" with billing, technical support and sales), and take criteria that spell out what counts as yes.

## What it does for you

- **No second runtime.** You add one library to the program you already have. No Python service to deploy, watch and restart.
- **No network.** It works on a machine with no internet, and nobody can raise your price or switch you off.
- **A boolean, not prose.** You get `true` or `false` and a probability, never a paragraph to parse or JSON to beg for.
- **Errors are errors.** A failure throws an exception (Java, C#) or returns an error (Go, C); it is never disguised as "no".
- **Safe from many threads.** Calls from any thread are allowed and run one at a time.

## The weak spots, said plainly

- **Size.** The download for one platform is about 600 MB and a running process holds about 1.5 GB. Accuracy was chosen over size.
- **Speed.** The first call loads the model and takes a few seconds. After that, about 0.1 to 0.3 seconds per call on a laptop processor (measured on an M1 Pro).
- **Accuracy.** 438 of 480 held-out yes/no tests right (91.2%), but the tests are machine-written, not reviewed by people.
- **English only,** for now.
- **Not in Maven Central or on nuget.org yet.** Node.js installs from npm, and C# from our own site: `curl -O https://DecisionGator.com/nuget/nuget.config`, then `dotnet add package DecisionGator` ([already have a `nuget.config`?](https://github.com/CarlFreeAiEngineer/DecisionGator/tree/main/csharp#install-it)). For Java and Go you fetch the prebuilt files with one command and add them from a local folder. Prebuilt for Apple silicon Macs, Linux x64 and Windows x64.

## Try it

```sh
git clone https://github.com/CarlFreeAiEngineer/DecisionGator.git
cd DecisionGator
uv run code/fetch_released.py --for java      # or csharp, go, node, python, rust, c
```

Then run the example for your language ([how](https://github.com/CarlFreeAiEngineer/DecisionGator/blob/main/examples/README.md)). Or, before downloading anything, [try it in your browser](https://DecisionGator.com/try.html) on your own sentence.

DecisionGator is free and open (Apache-2.0), with open training data and recipes: when it gets one of your cases wrong, you add an example and retrain.
