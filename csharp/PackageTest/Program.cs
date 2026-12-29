// Asks the installed NuGet package questions whose answers are known, the same ones as javascript/test/npm-package.mjs.
using System.Diagnostics;
using System.Runtime.InteropServices;
using DecisionGator;

void Expect(bool ok, string what) { if (!ok) throw new Exception("WRONG: " + what); }
DecisionGatorException Fails(Action call) { try { call(); } catch (DecisionGatorException e) { return e; } throw new Exception("WRONG: no error"); }

const string ask = "Is this person asking for an appointment?";
if (args.Contains("--no-model"))
{
    var missing = Fails(() => Decisions.IsYes("Any chance I could come in next Tuesday?", ask));
    Expect(missing.StatusCode == 2 && missing.Message.Contains("DECISIONGATOR_NO_DOWNLOAD"), missing.Message);
    Console.WriteLine("without the model and with the download forbidden: a clear error");
    return;
}
var clock = Stopwatch.StartNew();
await Bundle.PrepareAsync(Console.WriteLine);
long fetched = clock.ElapsedMilliseconds; clock.Restart();
Expect(Decisions.IsYes("Any chance I could come in next Tuesday?", ask), "asks for an appointment");
long first = clock.ElapsedMilliseconds; clock.Restart();
Expect(!Decisions.IsYes("Thanks, the haircut was great.", ask), "does not ask for one");
long second = clock.ElapsedMilliseconds;
Expect(Decisions.IsYesP("Any chance I could come in next Tuesday?", ask) > 0.9, "sure of it");
var teams = new[] { "billing", "technical support", "sales" };
Expect(Decisions.Choose("My card was charged twice for last month's invoice.", "Which team should handle this message?", teams) == 0, "billing");
Expect(Decisions.ChooseP("Any chance I could get a discount if we buy 50 licenses?", "Which team should handle this message?", teams)[0].Index == 2, "sales");
Expect(Fails(() => Decisions.IsYes(string.Concat(Enumerable.Repeat("word ", 400)), ask)).Message.Length > 0, "too long is an error");
Expect(Fails(() => Decisions.IsYes("", ask)).Message.Length > 0, "empty is an error");
Console.WriteLine($"{RuntimeInformation.RuntimeIdentifier}, {RuntimeInformation.FrameworkDescription}: all ok; model ready in {fetched} ms, first answer {first} ms, second {second} ms");
