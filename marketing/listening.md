# Listening: people who say they have the problem

Where people say, in their own words, that a language model will not give their program a clean answer (invalid or hollow JSON, a yes/no that needs begging). Newest first. Standing order: `MarkMan/specs/agent.md` step 5. What a search teaches about places goes in `MarkMan/specs/places.md`.

## Search words and places

- Reddit, through the Arctic Shift archive (reddit.com refuses scripts): "invalid JSON", "valid JSON", "json mode", "structured output", "yes or no", "classify text", "zero-shot", in r/LocalLLaMA, r/ollama, r/LLMDevs, r/OpenAI, r/ClaudeAI, r/csharp, r/java, r/MachineLearning, r/learnmachinelearning, r/LangChain, r/selfhosted, r/dotnet. Only r/LLMDevs gave real people with the problem; r/LocalLLaMA and r/ollama gave guides and spam. Signed in as u/DecisionGator, `fetch('/comments/<id>.json')` from the page reads a thread.
- community.openai.com (its Discourse search, last 30 days): invalid JSON, structured output, json_schema fails, malformed JSON. The one place with many fresh complaints, but about extraction, not decisions.
- Hacker News (Algolia, by date), Stack Overflow, GitHub issues, Hugging Face and Google AI forums: nothing fresh from a person with the problem (2026-12-14).
- Nobody found, in 30 days, saying in their own words "I just need a yes/no from text and an LLM is overkill". People describe the JSON pain; the yes/no need is ours to point out.

## Finds

| Date | Place, person | Their words | What became of it |
| --- | --- | --- | --- |
| 2026-11-29 | [r/LLMDevs](https://www.reddit.com/r/LLMDevs/comments/1y8ftwp/), u/Playful-Force5982 | "JSON that passes validation and says nothing" | reply drafted 2026-12-14, asked |
| 2026-11-21 | [r/LLMDevs](https://www.reddit.com/r/LLMDevs/comments/1y24jgp/), u/demirtasfurkan_ | "semantically invalid but syntactically valid output" | reply drafted 2026-12-14 (evidence check), asked |
| 2026-12-09 | [OpenAI forum](https://community.openai.com/t/1427823), mia8 | nullable fields come back as "" instead of null | extraction, not a decision; no reply |
| 2026-12-02 | [OpenAI forum](https://community.openai.com/t/1423987), baki.kucukcakiroglu | duplicate final_answer messages break strict JSON | an SDK bug; no reply |
| 2026-11-30 | [OpenAI forum](https://community.openai.com/t/1387951/9), Vickythe07 | "a stray sentence before the brace, a code fence around the payload" | thread is about choosing models; no reply yet |
| 2026-12-05 | [Hacker News](https://news.ycombinator.com/item?id=50770273), xeditai | 93% valid JSON but 21.7% passed the schema, unconstrained | data, not a complaint; HN allows no generated text |
