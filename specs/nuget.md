# The package on NuGet

`dotnet add package DecisionGator`. **State on 2026-12-31: published on our own site** ([below](#our-own-source)), **not on nuget.org**, which lets people in only with a Microsoft account; the product has none (below).

## What it is

- The same idea as [npm](npm.md): one package with the C# library and the released native files for all three platforms, without the 578 MB model. `csharp/DecisionGator/Model.cs` fetches the model on the first question, or on `Bundle.PrepareAsync()`, checks its SHA-256 and keeps it in `~/.cache/decisiongator/<version>/` (`%LOCALAPPDATA%\decisiongator` on Windows). That is npm's folder too, so a computer that has the one does not download again for the other. `DECISIONGATOR_CACHE` and `DECISIONGATOR_NO_DOWNLOAD=1` work as there.
- `Version`, `Sha256` and `Bytes` in `Model.cs`, `<Version>` in `DecisionGator.csproj` and the same three in `javascript/model.cjs` go with a release: change them together.
- The native files go in `decisiongator/<platform>/` beside the application (`DecisionGator.targets`), not in the usual `runtimes/` place, because an application that also uses Microsoft.ML.OnnxRuntime has another `libonnxruntime` there. With a runtime given (`-r win-x64`) only that platform's are copied.
- It names itself `decisiongator-nuget/<version>` when it fetches the model, which counts as the step `download` ([marketing.md](marketing.md)). Links in its README (`csharp/nuget-README.md`) carry `?s=nuget`.
- A bundle folder set by hand (`Bundle.Directory`, `DECISIONGATOR_BUNDLE`, or a copy beside the application) still comes first, so projects that use the source are unchanged.

## The second package: DecisionGator.Extensions.AI

Since 2026-12-30. An `IDecisionClient` for `Microsoft.Extensions.AI.Abstractions` 11.1.0 (still marked experimental there, so it may change: `MEAI001`), in `csharp/DecisionGator.Extensions.AI/`. Separate, so that the main package keeps depending on nothing. The two workflows below pack, test and publish both; keep the two `<Version>` lines the same.

What it decides, and why: an object given as state is read as `Name: value` lines, not JSON (80 questions of `data/evaluation-v2.jsonl`, 0.5.0: bare text 74 right, lines 74, JSON 72; Brier error 0.054, 0.059, 0.062). Too few to prove a difference between the three; lines were chosen because they were no worse than the bare text. Score questions are refused, because the model was never trained on scales and got 28% on DecisionBench's sample ([decision-bench.md](decision-bench.md)). A yes/no question with only one of its two descriptions gets "Anything else." for the other, since the library takes both or none; not measured.

## Making and testing one

`gh workflow run nuget-package.yml` takes the native files from the npm package on the web host (so make that first, `specs/npm.md`), packs, and on clean Linux, Mac and Windows machines builds `csharp/PackageTest`, checks the error when downloading is forbidden, asks the questions, then asks again with downloading forbidden. The package is the run's artifact `nupkg`.

## Our own source

https://DecisionGator.com/nuget/ is a package source made of plain files (since 2026-12-31), so C# programmers need not wait for nuget.org. Readers fetch its `nuget.config`, which takes `DecisionGator` and `DecisionGator.*` from us and everything else from nuget.org; that also keeps out a stranger's package of the same name there. The words they get are in [csharp/README.md](../csharp/README.md#install-it).

- **Publish:** run `nuget-package.yml`, `gh run download <run> -n nupkg -D <an empty folder>`, then `uv run code/publish_nuget_feed.py <that folder>`. It never replaces a published version.
- **Test:** `gh workflow run nuget-feed.yml` follows the reader's commands on clean Linux, Mac and Windows machines. NuGet keeps a source's index for 30 minutes, so after changing the source test with an empty `NUGET_HTTP_CACHE_PATH`.
- **What it lacks:** search. Visual Studio's "Browse" does not find it; the commands do.
- `dotnet add package NAME` without a version crashes ("Object reference not set") when a source has only the packages and no `RegistrationsBaseUrl`; that is what the folder `about/` is for.

## Publishing on nuget.org

1. The Microsoft account: `nuget@DecisionGator.com` (the domain's catch-all forwards to the owner's Gmail). Tried from the AgentVM on 2026-12-29: the emailed code was accepted, and the last step said "Account creation has been blocked. We have detected some unusual activity". It was not tried again from there. The owner tried on a phone on 2026-12-30 and could not get past the human check; asked again for another phone (request 39). nuget.org also takes any existing personal, work or school Microsoft account, and requires two-step sign-in on it ([Microsoft's page](https://learn.microsoft.com/en-us/nuget/nuget-org/individual-accounts)); do not use one that belongs to an employer.
2. Sign in at https://www.nuget.org/users/account/LogOn with it and choose the user name `DecisionGator`.
3. The user name's menu, "Trusted Publishing", add a policy: Repository Owner `CarlFreeAiEngineer`, Repository `DecisionGator`, Workflow File `nuget-publish.yml`, no environment. No key is stored anywhere.
4. `gh workflow run nuget-publish.yml -f user=DecisionGator` tests again and publishes. A version can be hidden later, never changed.
5. Then take the line about `nuget.config` out of (our own source stays up for those who use it), and put the plain install line in, `csharp/DecisionGator.Extensions.AI/README.md` (do this one before packing), `README.md`, `csharp/README.md`, the site's `languages.md` and `facts.md`.
