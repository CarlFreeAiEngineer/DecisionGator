# Claude 5.6 can miss your JSON schema and still answer "200 OK". What to check

*You asked for true or false. You got a success code, a bill, and an empty reply. Carl Free, 2026-12-28.*

It is a small job: read a customer's message, say whether they are cancelling. You did it properly. No begging for JSON in the prompt; you sent a schema, `{"cancel": boolean}`, and the API promised to stick to it.

Then you move to Claude Opus 5.6 or Sonnet 5.6. One night a reply comes back with status 200 and nothing in it. In a batch it is even filed under `succeeded`. Your code reads "no cancel flag" as "not cancelling", and the customer is charged for another month.

Nothing crashed. That is the problem.

## What changed

Anthropic's own page says it plainly: "In rare cases, a response might not match your schema. On models later than Claude 5.5, this stop reason can tell you when." The stop reason is `schema_enforcement_failed` ([their troubleshooting page](https://platform.claude.com/docs/en/build-with-claude/structured-outputs/troubleshooting), read 2026-12-28). It does not say how rare. You pay for the reply either way, and their libraries do not try again for you.

The same failure looks different depending on where you stand:

| Where you call it | What you see |
| --- | --- |
| Claude API | 200, `stop_reason` is `schema_enforcement_failed`, text empty or cut short |
| A batch | Result type `succeeded`, the same stop reason inside the message |
| `messages.parse()` in Python | A validation error if the JSON was cut short, or `parsed_output` is `None` |
| OpenAI-compatible endpoint | `finish_reason` is `length`, as if you had run out of tokens |
| Amazon Bedrock | A 400 error |

## The check, for one reply or a whole batch

One rule: no answer is not a "no". Keep three outcomes apart: yes, no, and nobody knows.

```python
import json

def read_flag(message, key):
    """True or False from a structured reply, or None when there is no usable answer."""
    if message.stop_reason != "end_turn":
        return None                      # schema_enforcement_failed, max_tokens, refusal ...
    texts = [b.text for b in message.content if b.type == "text"]
    try:
        value = json.loads(texts[-1])[key]
    except (IndexError, KeyError, TypeError, ValueError):
        return None
    return value if isinstance(value, bool) else None

def read_batch(results, key):
    """Each batch row's flag by custom_id. 'succeeded' alone proves nothing."""
    return {r.custom_id: read_flag(r.result.message, key) if r.result.type == "succeeded" else None
            for r in results}
```

Then, for every `None`:

1. **Throw the reply away and send it again, once.** Leave it out of the conversation history, and run none of its tool calls.
2. **If it fails twice, look at the prompt.** Anthropic's advice is to check that prompt and schema ask for the same keys and values.
3. **If it still fails, give it to a person,** and count it. That count, per schema and per model version, is the only "how rare" that matters to you.

You can test this today: their page has a schema that can never be matched, made to set off this stop reason.

We ran the code above on made-up replies built with Anthropic's Python library: a good one, an empty one, one cut in half, one with the wrong type, and a batch holding all of them. We have not seen the failure in live traffic and cannot tell you how often it happens.

## Or do not ask for JSON at all

If you are pulling ten fields out of an invoice, you need the big model and the check above. Stop reading here.

But look at what you asked for in the cancelling example. One bit. It went out as an essay prompt, came back wrapped in a schema, and the wrapping is the part that broke.

A function that returns a boolean has no wrapping:

```python
from decisiongator import is_yes

cancel = is_yes(message, "Is the customer asking to cancel?")
```

That is DecisionGator, a small model inside an ordinary library file. It runs on your own processor, with no key and no bill, and I make it, so here is the other side of the scale:

- **It is wrong more often than a big model is likely to be.** On our own 480 test questions it got 435 right (90.6%). On real tweets, asked whether they were offensive, 79.4%.
- **It reads about 180 words at a time.** Longer text gets you an error, not a guess.
- **It is about 600 MB.**

It was wrong 45 times in 480. It never once answered with nothing. Whether that is a good trade depends on your question, so try yours first.

[Run it in your browser](https://DecisionGator.com/try.html) on one of your own messages. Nothing you type leaves the page. It is free and open (Apache-2.0).
