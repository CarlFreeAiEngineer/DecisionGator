# Ideas: places not yet tried

Places found on 2026-12-06, none tried yet. Each line says how we know: **seen** (we checked it ourselves today), **found** (read in a source, link given), or **believed** (judgment, not checked). Reddit's rules could not be read firsthand (Reddit blocks agent browsers and `curl`), so read each forum's rules from a signed-in browser before drafting. The order to try them in is the plan in [README.md](README.md). When a place is tried, it gets its own page and a row in the campaign table, and its line here is removed.

## Lists of decision models (cheapest, permanent, exactly our people)

Since Jev launched (September 2026), programmers keep public lists of Jev-like models on GitHub. DecisionGator is in none of the four below; its rivals Laya, jevos and Kev are (seen, read with `gh api`, 2026-12-06). One pull request each, with words from `listings.md`.

- **AnotiaWang/awesome-decision-models**, 766 stars, updated 2026-12-04: "Pull requests welcome"; covers open-weight models, runtimes and SDKs. https://github.com/AnotiaWang/awesome-decision-models (seen)
- **v-modal/awesome-jev-tools**, 533 stars, updated 2026-12-04: sorted by job (classification, routing); its CONTRIBUTING.md has rules for AI-assisted work and how often one may submit, so read it first. https://github.com/v-modal/awesome-jev-tools (seen)
- **hellogumbo/awesome-jev**, 230 stars, updated 2026-12-06: add a project by pull request or by its "submit project" issue form; lists SDKs by language, which suits our seven. https://github.com/hellogumbo/awesome-jev (seen)
- **andyrewlee/awesome-system-one**, 80 stars, updated 2026-12-03: open and hosted alternatives to Jev, with a CONTRIBUTING.md. https://github.com/andyrewlee/awesome-system-one (seen)

- **imaurer/awesome-llm-json** (2,169 stars, the list about getting JSON out of LLMs, exactly our people): checked 2026-12-15 and skipped for now; its last 3 pull requests (2026-04 and 2026-05) were closed unmerged and nothing was merged since 2025-02. Try only if it wakes up. (seen)

## Leaderboards of decision models (found 2026-12-26)

- **DecisionBench** (Hanno-Labs, https://github.com/Hanno-Labs/decision-bench): takes results by pull request, has a "classifier" type that fits us, and wants an adapter for our model first. The best next one. Counted 2026-12-26 on 3,000 of its 23,900 rows: 78% fit our 256 tokens and 92% fit 512 (90% and 96% in its short wording). `choose` reads once per option and it has 26 options a row on average, so about 626,000 readings: quick on a rented GPU with the unshrunk weights, days on a processor with the released ones. The unshrunk 0.4.1 weights are not kept anywhere, so do it with the next released model, and keep that one's unshrunk weights. The way in, read 2026-12-26: put those weights on Hugging Face at a fixed commit; write an adapter beside `src/decision_bench/models/gliner25.py` (188 lines, the closest example) with tests for its three kinds of question; pull request to their code; after the merge, `decision-bench stage-result ... --model-type classifier --create-pr`. (seen)
- **Decision Bench** (atlan-oss, https://github.com/atlan-oss/decision-bench, board at https://decisionbench.ai; not the same as Hanno-Labs's): 1,071 pick-one questions, 2 to 6 options, 63 results published, takes outside results by pull request every week. Counted 2026-12-27: 258 questions fit our 256 tokens and 707 fit 512; the rest count as wrong, so even a perfect score on those that fit gives 66%, and the lowest on the board are Laya at 52.8% and nova-micro at 66.4%. We would be last. Worth it once a model reads about 2,000 tokens. (seen)
- **Jev Decision Index** (https://huggingface.co/spaces/multimodalart/jev-decision-index, 1,026 likes; named in r/LocalLLaMA as the place to look): needs a complete public run of about 110,000 requests, many far longer than we can read, and an unanswered one counts as wrong. We would be near the bottom; not before the model reads longer texts. (seen)
- **Typed Decision Leaderboard** (https://huggingface.co/spaces/mayafree/typed-decision-leaderboard, 43 likes): checks whether an LLM's answer can be trusted, which is not our job. (seen)
- Lists checked and skipped: yibie/awesome-jev (2,704 stars; must use Jev), logicrw/awesome-jev-projects (filled by its own robot, Jev projects only), glincker/awesome-selfhosted-ai (needs 100 stars), vaaaaanquish/Awesome-Rust-MachineLearning (asleep since 2022). (seen)

## Hacker News

- **Show HN.** Never posted (HN search, seen 2026-12-06). Jev stories draw large crowds: "Introducing System One Models and Jev" 1,989 points, "Jev in 25 Lines of Python" 692, "Ollaya: Ollama for open-source, Jev-style decision models" 618 (https://hn.algolia.com/?q=jev, seen). But Show HN posts of local Jev-like models mostly got 1 to 6 points; the best were Flide at 127 (https://news.ycombinator.com/item?id=50421155) and Jevstiller at 67 (https://news.ycombinator.com/item?id=49891769) (seen). Both led with one sharp, measurable claim. Ours: a library file from seven languages, no Python, no network. (found)

## Reddit

- **r/LocalLLaMA**: the home of local models. A mirror of its wiki says: 5 karma in the subreddit to post, self-promotion kept to about a tenth of a member's posts, and makers must say they made it. https://r.datuan.dev/r/LocalLLaMA/wiki/index (found; check the live rules)
- **r/voiceagents**, the next post (ask for it once the r/LLMDevs post is up, on another day): people building AI that listens to calls, about 4 posts a day; makers who bring measurements get the votes. Rules read signed in 2026-12-26: "You can share projects, companies, and launches as long as you include real value such as technical insights"; nothing against AI-written text. Draft: [drafts/2026-12-27-voiceagents-questions-post.md](drafts/2026-12-27-voiceagents-questions-post.md), title "I tested a small model as the 'did somebody just ask something?' switch on real meetings. It barely beat a word list." (seen)
- **r/Python**: showcase posts only inside its monthly or daily thread (rule 1, read signed in 2026-12-26), with "What My Project Does", "Target Audience" and "Comparison". Worth a comment there, not a post. (seen)
- **r/java, r/csharp, r/golang**: the second group of people, programmers outside Python. A post there faces almost no rival of this kind. (believed; rules not read)

## Newsletters

- **PyCoder's Weekly**: a "Submit Your Link" form for projects; no promise every link is used. https://pycoders.com/submit (found)
- **Console.dev**: reviews 2 or 3 developer tools a week, no paid reviews; suggestions by email to the address on its About page. https://console.dev/about and https://console.dev/selection-criteria (found)

## Hugging Face

- **A model page and a Space.** Nothing is on Hugging Face under the name (seen, its search API returned nothing), and the project's README already says it intends to publish there. A model page with a good model card is where people searching for small classifiers look, gives a public download count, and is a strong portfolio piece. A Space could also host the try page on a real name until DecisionGator.com is set up. (believed)

## Ways, not places

- **A technical write-up** of the hardest part: why plain 8-bit dropped accuracy to 56% and mixed 4-bit and 8-bit kept it above 90%, from `reports/accuracy-v4.1.md`. Serves programmers and people hiring AI engineers at once; post it on the owner's own site and link it from the Show HN comments. (believed)
