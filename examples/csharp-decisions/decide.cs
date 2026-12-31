#!/usr/bin/env dotnet
// Your first decision through Microsoft.Extensions.AI, with the model inside this program.
// No server, no key, no project file. The first run downloads the model once (578 MB).
// Needs the .NET 10 SDK or newer; the nuget.config beside this file says where DecisionGator comes from.
//   cd examples/csharp-decisions && dotnet run decide.cs
// Adapted from 01-decide.cs in github.com/luisquintanilla/dotnet-decision-samples (MIT, Copyright (c) 2026 Luis Quintanilla).
#:package Microsoft.Extensions.AI@11.1.0
#:package DecisionGator.Extensions.AI@0.5.0
#:property PublishAot=false
#:property NoWarn=$(NoWarn);MEAI001

using System.ComponentModel;
using DecisionGator;
using Microsoft.Extensions.AI;

using IDecisionClient client = new DecisionGatorClient();

var definition = DecisionDefinition<TicketDecision>.Create(builder =>
{
    builder.Choice(result => result.Category);
    builder.BinaryProbability(result => result.RefundProbability, "Is the customer asking for a refund?");
    builder.Choice(result => result.Urgency);
});

foreach (var ticket in new[]
{
    new SupportTicket("T-1001", "I cannot sign in after resetting my password, and my team is blocked."),
    new SupportTicket("T-1002", "Hi, it's Fatima again. I was charged twice and I'm really anxious about rent this month."),
})
{
    DecisionResponse<TicketDecision> response = await client.GetDecisionAsync(ticket, definition);
    Console.WriteLine($"\n{ticket.Id}: {ticket.Text}");
    foreach (var (category, p) in response.GetChoiceDistribution(result => result.Category)) Console.WriteLine($"  {category,-10} {p:P1}");
    foreach (var (urgency, p) in response.GetChoiceDistribution(result => result.Urgency)) Console.WriteLine($"  {urgency,-10} {p:P1}");
    Console.WriteLine($"  Refund     {response.Result.RefundProbability:P1}");
}

public sealed record SupportTicket(string Id, string Text);

public sealed record TicketDecision(
    [Description("Classify the customer's main concern.")] TicketCategory Category,
    double RefundProbability,
    [Description("How soon must someone deal with this?")] Urgency Urgency);

public enum TicketCategory
{
    [Description("Payment, invoice, or charge concerns.")] Billing,
    [Description("Product defects, errors, or outages.")] Technical,
    [Description("Sign-in, profile, or account access.")] Account,
}

public enum Urgency
{
    [Description("Can wait for normal processing.")] Low,
    [Description("Should be handled today.")] Medium,
    [Description("Needs immediate attention.")] High,
}
