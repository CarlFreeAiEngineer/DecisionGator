# DecisionGator for C# and .NET

Your software probably needs this.

```csharp
using DecisionGator;

if (Decisions.IsYes("Can we meet on Friday?", "Is the user asking for an appointment?"))
    ShowAvailableTimes();
```

## Install it

In your project's folder:

```text
curl -O https://DecisionGator.com/nuget/nuget.config
dotnet add package DecisionGator
```

In Windows PowerShell, write `curl.exe` for `curl`. The first line tells .NET to get DecisionGator from our site and everything else from nuget.org as before; we are not on nuget.org yet. **If your project already has a `nuget.config`, do not run it** (it would replace yours): add the source `https://DecisionGator.com/nuget/index.json` to your own file instead, and, if yours has a `packageSourceMapping`, the patterns `DecisionGator` and `DecisionGator.*`. Commit the file, so that your colleagues and your build server find the package too.

The package is 40 MB and has the native files for Windows x64, Linux x64 and Apple silicon Macs. The first question downloads the 578 MB model once ([what to know first](nuget-README.md#know-this-first)). The rest of this page is for working from the source.

## From the source

`csharp/DecisionGator/` is a small .NET 8 class library that calls the native component through P/Invoke. No C++ projects, no glue code to compile, no server. Applications reference the project (or a build of it) and ship a native bundle beside their program.

## Getting the native bundle

The library, model, tokenizer, and manifest are one folder per platform, fetched with `uv run code/fetch_released.py --only macos-arm64` (or `linux-x64`, `windows-x64`) into `released/`. At run time the wrapper looks for the native library in this order:

1. `Bundle.Directory`, if your code sets it before the first call.
2. The `DECISIONGATOR_BUNDLE` environment variable.
3. A `decisiongator` folder next to the application.
4. The application folder itself.

The package above ([how it is made](../specs/nuget.md)) needs none of this: when none of these places has a bundle, it uses its own files and fetches the model once.

In each place it first looks for the one-file library, `decisiongator_standalone.dll` (or `libdecisiongator_standalone.so` / `.dylib`), which has the model built in; see [code/standalone](../code/standalone/README.md). With that file next to your executable there is nothing else to copy.

For deployment, copy the whole bundle folder into a `decisiongator` directory next to your executable and nothing needs configuring. The library is loaded by absolute path so it can find its model files beside itself.

## API

| Call | Returns |
| --- | --- |
| `Decisions.IsYes(content, question, criteria?, threshold = 0.5)` | `bool`, true when p(yes) >= threshold |
| `Decisions.IsYesP(content, question, criteria?)` | `double` from 0 to 1 |
| `Decisions.Choose(content, question, options, criteria?, threshold = 0)` | index of the best option, or -1 when below threshold |
| `Decisions.ChooseP(content, question, options, criteria?)` | every option as `Choice(Index, P)`, best first, probabilities summing to one |

`Criteria` is a record with `Yes` and `No` strings describing what counts as each answer. Native failures throw `DecisionGatorException` with a `StatusCode`; invalid thresholds throw `ArgumentOutOfRangeException`. An error is never returned as `false` or `-1`.

The first call loads the bundle and takes a few seconds; later calls reuse it and take about a tenth to a third of a second on a laptop CPU with the 0.4.1 model (see [the 0.4.1 report](../reports/accuracy-v4.1.md)). Calls are safe from any thread and run one at a time. Keep the component loaded for the life of the process; do not call it from process-exit handlers.

## Through Microsoft.Extensions.AI

[DecisionGator.Extensions.AI](DecisionGator.Extensions.AI/README.md) is an `IDecisionClient`, the interface for decision models that Microsoft added to .NET in December 2026: `new DecisionGatorClient()` in place of a client that talks to a server. Install it like the library: the same first line, then `dotnet add package DecisionGator.Extensions.AI`. It is separate, so the library itself still depends on nothing. Its test: `cd csharp/ExtensionsTest && DECISIONGATOR_BUNDLE=../../released/linux-x64 dotnet run`.

## Run the smoke test

Install the .NET SDK with your package manager (`brew install --cask dotnet-sdk`, `winget install Microsoft.DotNet.SDK.8`, or your distribution's package), then:

```text
cd csharp/Smoke
DECISIONGATOR_BUNDLE=../../released/macos-arm64 dotnet run
```

On Windows, set the variable to `..\..\released\windows-x64` first. The output shows a refund yes/no pair, a criteria-and-threshold call, a `Choose` ranking, and an error reported as an exception. The library targets .NET 8; the smoke app rolls forward to whatever newer runtime is installed.

Tested on macOS arm64 with .NET SDK 10.0.401 and the 0.4.1 Mac bundle (about 620 MB; the smoke program's refund, criteria, choice, and error cases all behave as expected). On 2026-12-29 the package's test (`PackageTest/`) also ran on clean Linux x64, Windows x64 and Mac machines with .NET 10.
