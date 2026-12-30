// Asks through Microsoft's IDecisionClient, typed and untyped, and checks that what we cannot answer is an error.
using System.ComponentModel;
using DecisionGator;
using Microsoft.Extensions.AI;

void Expect(bool ok, string what) { if (!ok) throw new Exception("WRONG: " + what); }
async Task Fails<T>(Func<Task> call, string word) where T : Exception
{
    try { await call(); } catch (T e) { Expect(e.Message.Contains(word), e.Message); return; }
    throw new Exception("WRONG: no error about " + word);
}

using IDecisionClient client = new DecisionGatorClient();

// The README's example, word for word.
var ticket = new Ticket("Charged twice", "My card was charged twice for last month's invoice. Please send one of them back.");
var definition = DecisionDefinition<TicketDecision>.Create(ask =>
{
    ask.Choice(t => t.Team, "Which team should handle this message?");
    ask.BinaryProbability(t => t.WantsRefund, "Is the customer asking for a refund?");
});
var decision = (await client.GetDecisionAsync(ticket, definition)).Result;
Console.WriteLine(decision);
Expect(decision.Team == Team.Billing, "billing");
Expect(decision.WantsRefund > 0.9, "wants a refund");

// The plain way: text in, one answer per question, in order, with the ids kept.
const string text = "Any chance I could come in next Tuesday?";
const string appointment = "Is this person asking for an appointment?";
var response = await client.GetDecisionAsync(text, new DecisionQuestion[]
{
    new BinaryDecisionQuestion("appointment", appointment),
    new ChoiceDecisionQuestion("what", new DecisionCandidate[] { new("a", "a complaint"), new("b", "a request for an appointment"), new("c", "a thank-you note") }, "What is this message?"),
    new BinaryDecisionQuestion("described", null, "The writer wants to visit.", "The writer is complaining."),
    new ChoiceDecisionQuestion("only", new DecisionCandidate[] { new("one", "the only one") }),
});
Expect(response.Answers.Select(a => a.QuestionId).SequenceEqual(new[] { "appointment", "what", "described", "only" }), "ids in order");
double p = ((BinaryDecisionAnswer)response.GetAnswer("appointment")).TrueProbability;
Expect(p == Decisions.IsYesP(text, appointment), "the same number as the library gives");
var what = (ChoiceDecisionAnswer)response.GetAnswer("what");
Expect(what.SelectedCandidateId == "b" && Math.Abs(what.Probabilities.Sum(x => x.Value) - 1) < 1e-6, "an appointment");
Expect(((BinaryDecisionAnswer)response.GetAnswer("described")).TrueProbability > 0.5, "described");

// Text as content, not state.
var asContent = await client.GetDecisionAsync(new DecisionRequest(new[] { new BinaryDecisionQuestion("q", appointment) }) { Contents = new AIContent[] { new TextContent(text) } });
Expect(((BinaryDecisionAnswer)asContent.Answers[0]).TrueProbability == p, "content reads like state");

Expect(client.GetService<DecisionClientMetadata>()!.SupportedKinds!.Count == 2, "metadata");
var yes = new BinaryDecisionQuestion("q", appointment);
await Fails<NotSupportedException>(() => client.GetDecisionAsync(text, new DecisionQuestion[] { yes, new ScoreDecisionQuestion("urgency", new DecisionScoreLevel[] { new("low", "Can wait."), new("high", "Cannot wait.") }, "How urgent is it?") }), "scale");
await Fails<NotSupportedException>(() => client.GetDecisionAsync(text, new[] { yes }, new AIContent[] { new DataContent(new byte[] { 1 }, "image/png") }), "text only");
await Fails<ArgumentException>(() => client.GetDecisionAsync(new DecisionRequest(new[] { yes })), "no text");
await Fails<DecisionGatorException>(() => client.GetDecisionAsync(string.Concat(Enumerable.Repeat("word ", 600)), new[] { yes }), "");
try { await client.GetDecisionAsync(text, new[] { yes }, cancellationToken: new CancellationToken(true)); Expect(false, "not cancelled"); } catch (OperationCanceledException) { }
Console.WriteLine("Microsoft.Extensions.AI: all ok");

record Ticket(string Subject, string Body);
record TicketDecision(Team Team, double WantsRefund);
enum Team { [Description("billing")] Billing, [Description("technical support")] Support, [Description("sales")] Sales }
