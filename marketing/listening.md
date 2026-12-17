# Listening: people who say they have the problem

Where people say, in their own words, that a language model will not give their program a clean answer (invalid or hollow JSON, a yes/no that needs begging). Newest first. Standing order: `MarkMan/specs/agent.md` step 5. What a search teaches about places goes in `MarkMan/specs/places.md`.

## Search words and places

- Reddit, through the Arctic Shift archive (reddit.com refuses scripts): "invalid JSON", "valid JSON", "json mode", "structured output", "yes or no", "classify text", "zero-shot", in r/LocalLLaMA, r/ollama, r/LLMDevs, r/OpenAI, r/ClaudeAI, r/csharp, r/java, r/MachineLearning, r/learnmachinelearning, r/LangChain, r/selfhosted, r/dotnet. Only r/LLMDevs gave real people with the problem; r/LocalLLaMA and r/ollama gave guides and spam. Signed in as u/DecisionGator, `fetch('/comments/<id>.json')` from the page reads a thread.
- community.openai.com (its Discourse search, last 30 days): invalid JSON, structured output, json_schema fails, malformed JSON. The one place with many fresh complaints, but about extraction, not decisions.
- Hacker News (Algolia, by date), Stack Overflow, GitHub issues, Hugging Face and Google AI forums: nothing fresh from a person with the problem (2026-12-14).
- 2026-12-15: Arctic Shift's `query` search timed out every time (422); pulling each subreddit's newest posts and filtering locally worked (posts only). r/LLMDevs again the best place; r/LangChain bans self-promotion outright (rule 2, permanent ban), so no maker replies there; r/AI_Agents, r/LocalLLaMA, r/ollama, community.openai.com, Stack Overflow and GitHub issues gave nothing worth answering this week.
- 2026-12-16: Arctic Shift answered 422 for r/LLMDevs posts with `limit=100`, but `limit=50` with `after=` one day back worked (two calls cover two days). The signed-in page's `/r/<name>/new/.json` returned an HTML page, not JSON, though `/comments/<id>.json` still works. r/LLMDevs again the only place with someone asking our question; r/AI_Agents, r/PromptEngineering, r/LocalLLaMA and r/learnmachinelearning gave builders showing tools, not people with the problem.
- 2026-12-17: Arctic Shift posts and comments over about 30 subreddits, paged by day 12-10 to 12-16 (50 a call, so busy ones only partly covered), plus community.openai.com. New place with the problem: r/n8n (264K), where automation builders route tickets and documents with an AI step; but its rules ban AI-written posts ("No AI Slop") and promoting your own tools (read signed in), so no maker reply there. r/LangChain had a fresh one (cost per classification call) but bans makers. Nothing from r/LocalLLaMA, r/MachineLearning, r/csharp, r/dotnet, r/java, r/golang, r/rust.
- Nobody found, in 30 days, saying in their own words "I just need a yes/no from text and an LLM is overkill". People describe the JSON pain; the yes/no need is ours to point out.

## Finds

| Date | Place, person | Their words | What became of it |
| --- | --- | --- | --- |
| 2026-12-16 | [r/n8n](https://www.reddit.com/r/n8n/comments/1ym7ctm/), u/InterestingEgg2539 (comment) | "standard models are confidently wrong when someone uploads a weirdly formatted invoice" | r/n8n bans AI-written text and own-tool promotion; no reply |
| 2026-12-16 | [r/LangChain](https://www.reddit.com/r/LangChain/comments/1ymeh5e/), u/SiriusBlack003 | "classify tickets and trigger routing decisions at scale. Budget is tight" | r/LangChain bans makers; no reply |
| 2026-12-15 | [r/n8n](https://www.reddit.com/r/n8n/comments/1ylg0mj/), u/Rizkysiska | "the JSON is malformed or a field is out of range and it fails silently" | r/n8n rules forbid a maker's reply; no reply |
| 2026-12-15 | [r/LLMDevs](https://www.reddit.com/r/LLMDevs/comments/1yleenp/), u/General-Deal-3894 | "wrapped JSON in markdown fences and roughly doubled my latency" | a tool launch, not a request for help; no reply |
| 2026-12-15 | [r/LLMDevs](https://www.reddit.com/r/LLMDevs/comments/1yli18r/), u/Ok-Buyer-9421 | "what matters is cost per correct decision, false approvals, latency and unnecessary escalations" | reply drafted with our wrong-accepts number, asked (request 12) |
| 2026-12-14 | [r/LLMDevs](https://www.reddit.com/r/LLMDevs/comments/1ykiefi/), u/angrathias | "the LLM came out better. But then a specially trained classifier could do it better and faster" | 2 days old, and r/LLMDevs's 2 a day are used; no reply |
| 2026-12-14 | [r/LLMDevs](https://www.reddit.com/r/LLMDevs/comments/1yl0w2c/), u/Toemking | "fewer mistakes overall, just way more confident ones that blew past the gate" | reply drafted for 2026-12-16, asked (request 11); its last line updated 2026-12-16 with the measured number |
| 2026-12-14 | [r/LangChain](https://www.reddit.com/r/LangChain/comments/1ykllhm/), u/Due-Particular-329 | "forcing json can make some models invent a value instead of saying they dont know" | advice, and r/LangChain bans makers; no reply |
| 2026-12-11 | [r/LLMDevs](https://www.reddit.com/r/LLMDevs/comments/1yik5kx/), u/NotHerBot | "How many times do you rerun a small local model's JSON ... before trusting it" | well answered already; no reply |
| 2026-11-29 | [r/LLMDevs](https://www.reddit.com/r/LLMDevs/comments/1y8ftwp/), u/Playful-Force5982 | "JSON that passes validation and says nothing" | reply posted 2026-12-15 (request 8) |
| 2026-11-21 | [r/LLMDevs](https://www.reddit.com/r/LLMDevs/comments/1y24jgp/), u/demirtasfurkan_ | "semantically invalid but syntactically valid output" | reply posted 2026-12-15 (request 8, evidence check) |
| 2026-12-09 | [OpenAI forum](https://community.openai.com/t/1427823), mia8 | nullable fields come back as "" instead of null | extraction, not a decision; no reply |
| 2026-12-02 | [OpenAI forum](https://community.openai.com/t/1423987), baki.kucukcakiroglu | duplicate final_answer messages break strict JSON | an SDK bug; no reply |
| 2026-11-30 | [OpenAI forum](https://community.openai.com/t/1387951/9), Vickythe07 | "a stray sentence before the brace, a code fence around the payload" | thread is about choosing models; no reply yet |
| 2026-12-05 | [Hacker News](https://news.ycombinator.com/item?id=50770273), xeditai | 93% valid JSON but 21.7% passed the schema, unconstrained | data, not a complaint; HN allows no generated text |
