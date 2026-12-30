using System.Text;
using System.Text.Json;
using Microsoft.Extensions.AI;

namespace DecisionGator;

/// <summary>
/// DecisionGator as an <see cref="IDecisionClient"/>: the model runs inside this process, with no server and no key.
/// It answers binary and choice questions about text. A score question, an image or any other content it cannot read
/// throws <see cref="NotSupportedException"/>; text over the model's limit throws <see cref="DecisionGatorException"/>.
/// </summary>
public sealed class DecisionGatorClient : IDecisionClient
{
    private const string ModelId = "decisiongator";

    private static readonly DecisionClientMetadata Metadata =
        new("decisiongator", null, ModelId, new[] { DecisionKind.Binary, DecisionKind.Choice });

    /// <inheritdoc />
    public Task<DecisionResponse> GetDecisionAsync(
        DecisionRequest request, DecisionOptions? options = null, CancellationToken cancellationToken = default)
    {
        ArgumentNullException.ThrowIfNull(request);
        // Everything is read before anything is asked, so a request we cannot answer in full costs no time.
        string text = Input(request);
        var asks = request.Questions.Select(question => Prepare(question, text)).ToArray();
        return Task.Run(() =>
        {
            var answers = new List<DecisionAnswer>(asks.Length);
            foreach (var ask in asks)
            {
                cancellationToken.ThrowIfCancellationRequested();
                answers.Add(ask());
            }
            return new DecisionResponse(answers) { ModelId = ModelId };
        }, cancellationToken);
    }

    /// <inheritdoc />
    public object? GetService(Type serviceType, object? serviceKey = null)
    {
        ArgumentNullException.ThrowIfNull(serviceType);
        return serviceKey is not null ? null
            : serviceType == typeof(DecisionClientMetadata) ? Metadata
            : serviceType.IsInstanceOfType(this) ? this : null;
    }

    /// <summary>Does nothing: the model stays loaded for the life of the process and every client shares it.</summary>
    public void Dispose() { }

    private static Func<DecisionAnswer> Prepare(DecisionQuestion question, string text)
    {
        string ask = Text(question.Instructions, $"the instructions of question '{question.Id}'");
        switch (question)
        {
            case BinaryDecisionQuestion binary:
                string? yes = binary.TrueDescription is { } t ? Text(t, $"question '{question.Id}'") : null;
                string? no = binary.FalseDescription is { } f ? Text(f, $"question '{question.Id}'") : null;
                if (ask.Length == 0) // then Microsoft's type guarantees both descriptions
                    return () => new BinaryDecisionAnswer(question.Id,
                        Decisions.ChooseP(text, "Which of these is true?", new[] { yes!, no! }).First(c => c.Index == 0).P);
                // The library takes a rule for yes and one for no together, so a missing one is said in plain words.
                var criteria = yes is null && no is null ? null
                    : new Criteria(yes ?? "Anything else.", no ?? "Anything else.");
                return () => new BinaryDecisionAnswer(question.Id, Decisions.IsYesP(text, ask, criteria));

            case ChoiceDecisionQuestion choice:
                var ids = choice.Candidates.Select(c => c.Id).ToArray();
                var descriptions = choice.Candidates.Select(c => Text(c.Description, $"candidate '{c.Id}'")).ToArray();
                if (ids.Length == 1)
                    return () => new ChoiceDecisionAnswer(question.Id, ids[0], new[] { new DecisionProbability(ids[0], 1) });
                return () =>
                {
                    var ranked = Decisions.ChooseP(text, ask.Length == 0 ? "Which of these fits best?" : ask, descriptions);
                    return new ChoiceDecisionAnswer(question.Id, ids[ranked[0].Index],
                        ranked.Select(c => new DecisionProbability(ids[c.Index], Math.Clamp(c.P, 0, 1))).ToArray());
                };

            default:
                throw new NotSupportedException(
                    $"DecisionGator answers binary and choice questions; '{question.Id}' is a {question.Kind} question. " +
                    "It was never trained to give points on a scale. Ask it as a choice between the levels instead, and test that on your own texts.");
        }
    }

    // State first, then the text contents, a blank line between them.
    private static string Input(DecisionRequest request)
    {
        var parts = new List<string>();
        if (request.State is { } state) parts.Add(Plain(state));
        if (request.Contents.Count > 0) parts.Add(Text(request.Contents, "the contents"));
        string text = string.Join("\n\n", parts.Where(part => part.Length > 0));
        return text.Length > 0 ? text
            : throw new ArgumentException("The request holds no text: set State, Contents or both.", nameof(request));
    }

    // A string is its own text. An object becomes one "name: value" line per property, anything nested stays JSON.
    private static string Plain(JsonElement state)
    {
        if (state.ValueKind != JsonValueKind.Object) return Value(state);
        var lines = new StringBuilder();
        foreach (var property in state.EnumerateObject())
            lines.Append(property.Name).Append(": ").Append(Value(property.Value)).Append('\n');
        return lines.ToString().TrimEnd('\n');
    }

    private static string Value(JsonElement value) => value.ValueKind switch
    {
        JsonValueKind.String => value.GetString()!,
        JsonValueKind.Null => "",
        _ => value.GetRawText(),
    };

    private static string Text(IEnumerable<AIContent> contents, string where) => string.Join("\n\n", contents.Select(content =>
        content is TextContent text ? text.Text
        : throw new NotSupportedException($"DecisionGator reads text only; {where} holds {content.GetType().Name}.")));
}
