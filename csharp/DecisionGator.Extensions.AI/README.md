# DecisionGator for Microsoft.Extensions.AI

.NET has an interface for decisions now: `IDecisionClient`. You hand it a question and get a probability back, not a paragraph. But the model behind it usually sits on a server: somebody else's, with a key and a bill, or one you install and keep running beside your program.

This one runs inside your program. No server, no key, and your customer's words never leave the machine.

Not on nuget.org yet, so the first line tells .NET to get DecisionGator from our site ([already have a `nuget.config`?](https://github.com/CarlFreeAiEngineer/DecisionGator/tree/main/csharp#install-it)):

```
curl -O https://DecisionGator.com/nuget/nuget.config
dotnet add package DecisionGator.Extensions.AI
dotnet add package Microsoft.Extensions.AI
```

```csharp
#pragma warning disable MEAI001 // Microsoft marks its decision types as experimental
using System.ComponentModel;
using DecisionGator;
using Microsoft.Extensions.AI;

using IDecisionClient client = new DecisionGatorClient();

var ticket = new Ticket("Charged twice", "My card was charged twice for last month's invoice. Please send one of them back.");
var definition = DecisionDefinition<TicketDecision>.Create(ask =>
{
    ask.Choice(t => t.Team, "Which team should handle this message?");
    ask.BinaryProbability(t => t.WantsRefund, "Is the customer asking for a refund?");
});
var decision = (await client.GetDecisionAsync(ticket, definition)).Result;
// TicketDecision { Team = Billing, WantsRefund = 0.93 }

record Ticket(string Subject, string Body);
record TicketDecision(Team Team, double WantsRefund);
enum Team { [Description("billing")] Billing, [Description("technical support")] Support, [Description("sales")] Sales }
```

Already using `IDecisionClient` with another model? Change the line that creates the client, then test your cutoffs again: every model is sure in its own way.

## What it does and does not do

- **Binary and choice questions**, several in one request. Each is asked on its own, and a choice reads the text once per candidate, so ten candidates take about ten times as long as one yes/no question.
- **No score questions.** The model was never trained to give points on a scale, so it throws `NotSupportedException` rather than guess. Ask for the levels as a choice instead, and test that on your own texts.
- **Text only.** An image or any other content throws `NotSupportedException`.
- **State:** a string is read as it is. An object is read as one `Name: value` line per property. On 80 test questions this did as well as the bare text (74 right both ways; as JSON, 72). A choice reads each candidate's description, never its id.
- **512 tokens at a time**, about 380 words with the question. Longer text throws `DecisionGatorException`, never a silent cut.
- **The first question downloads the model once: 578 MB.** To fetch it ahead of time: `await Bundle.PrepareAsync();`.

How often it is right, what it runs on and what it needs: [the DecisionGator package](https://github.com/CarlFreeAiEngineer/DecisionGator/blob/main/csharp/nuget-README.md). Free, Apache-2.0. Source and tests: [the repository](https://github.com/CarlFreeAiEngineer/DecisionGator/tree/main/csharp).
