Reddit: DecisionGator's account and the rules of the communities we might post in.

## The account

- Place: Reddit (https://www.reddit.com/)
- Username: u/DecisionGator
- Sign-in email: reddit@DecisionGator.com (the catch-all forwards it to the owner's Gmail)
- Password: in `~/creds` at `passwords/reddit.com/DecisionGator/password` (username beside it at `passwords/reddit.com/DecisionGator/username`)
- Made: 2026-12-13, by email sign-up (not Google), from the `decisiongator` desktop in the AgentVM. The 6-digit code was read from the owner's Gmail by IMAP. The account was created at the username and password step; the optional birthday step after it did not submit and was skipped.
- Birthday: set 2026-12-14 to January 1, 1990, when the submit page asked for one (the account is the product's, not a person's; Reddit requires a date).
- 2026-12-14: the first post (r/SideProject, approved as request 7) was removed by Reddit's own site-wide filter the moment it went up (`removed_by_category: "reddit"` in `/user/DecisionGator/submitted.json`), as happened to EndlessMind's new account (MarkMan `specs/lessons.md`). old.reddit.com's submit form asks a new account for a captcha; the new site's form does not. The r/coolgithubprojects post is held until the account has some history (replies asked for 2026-12-14).
- 2026-12-21, 15:22 UTC: the owner posted the title and GitHub link himself in r/coolgithubprojects (https://www.reddit.com/r/coolgithubprojects/comments/1yq9grx/) and, 29 seconds later, in r/OpenSourceAI (https://www.reddit.com/r/OpenSourceAI/comments/1yq9h7k/; no rules listed when read 2026-12-22), then deleted request 25, which was logged as a no. Both went up as bare links with no body text, and both are still up on 2026-12-22: Reddit's filter let the week-old account through this time. A deleted draft does not prove that nothing was posted: read `/user/DecisionGator/submitted.json` first.
- 2026-12-24: at the owner's word (requests 29 and 30, "Please post this yourself without my help") the agent posted two comments through the signed-in browser. No captcha and no warning right after. If a "Verify you're human" box appears, stop and tell the owner; only a person can pass it.
- 2026-12-26: at the owner's word (request 32) the agent posted in r/LLMDevs through the new site's form, `https://www.reddit.com/r/LLMDevs/submit/?type=TEXT&title=...&text=...`; no "not a robot" box (old.reddit.com's form has one). Text filled in from the address keeps its `**` as plain characters: choose More options, "Switch to Markdown", then put the text in again, because the switch writes `\*\*`. The flair list hides most flairs behind "View all".
- The account is new, with no karma and no history. Several communities below distrust that (drive-by posts, first post being your own project), so comment and take part for a while before posting the project.

## Communities

Rules read 2026-12-13 from `/r/NAME/about/rules.json` and `/r/NAME/about.json`, signed in. None of them states a minimum account age or karma in its rules or sidebar; hidden automatic filters may still remove posts from a brand-new account.

A rule that recurs: many of these communities remove or ban for AI-written post text, and some for AI-written code. Write every post by hand, in a plain human voice.

### r/LocalLLaMA (902,318 members)

Allowed with conditions. Rule 4 "Limit Self-Promotion": "self-promotion should not be more than 10% of your content" and "Affiliation must be disclosed: No engagement farming, No 'I found this..'". Rule 3 also says "Completely/primarily LLM generated copy, code is not allowed."

### r/csharp (332,765 members)

Allowed with conditions. Rule 6: "Posting of development tools and libraries are generally allowed", but a post "designed to promote your own product or company" will likely be removed; the test is whether it is "made to benefit the subscribers". Rule 7 removes projects "predominantly written by AI", and rule 2 forbids "links to pre-compiled binaries or executables", so link the source.

### r/dotnet (248,446 members)

Allowed with conditions. Rule 4 "Self-Promotion": a post highlighting a product or library must "be posted on weekends", "be flaired with the 'Promotion' flair", "not be written by AI", and "be restricted to major or minor release versions (e.g 'v1.3')".

### r/golang (386,497 members)

Allowed with conditions. Rule 9 welcomes "Announcements & articles about open source Go libraries". The project wiki asks for a clear purpose, goals versus results, no engagement hooks and no deception ("Just post your project directly"); projects with "a few months of effort, one contributor, and no real-world usage" belong in the weekly pinned "Small Projects" thread. Rule 12: "No GPT or other AI-generated content is allowed as posts".

### r/java (413,274 members)

Forbidden in practice. Rule 9 "No AI": "We explicitly forbid any form of AI generated/worked over content, or AI supported or vibe coded programs", with "an instant, permanent, and irrevocable ban". Post here only if no part of the code or text had AI help.

### r/rust (435,399 members)

Allowed with conditions. Rule 7: "Libraries & Developer Tools for Rust developers are allowed if they follow the No Code Dumps rules", while "Applications who just happen to be written in Rust are not on-topic". The rules wiki limits your own content to "one such submission per week" and wants a title with context ("Announcing libfoo 1.0: a library to foo your bars"). Rule 6: AI-looking content "may be removed".

### r/Python (1,527,020 members)

Allowed only in the showcase thread. Rule 1 "No showcase posts": "Please post your showcases in the appropriate monthly showcase post or a daily thread instead." Rules 4 and 11 still ask a project post to include a description, a link to source code, and the sections "What My Project Does", "Target Audience" and "Comparison".

### r/MachineLearning (3,087,108 members)

Allowed with conditions. Rule 2 forbids promoting paid products but accepts posts that offer "sufficient value to the community" where "the intent is to share a resource or collect feedback", at the moderators' discretion; rule 3 bans "strategic marketing campaigns" with a permanent ban. Use the "Project" flair and write real technical content.

### r/SideProject (938,021 members)

Allowed. It has no community rules of its own (only Reddit's site rules) and exists "for sharing and receiving constructive feedback on side projects". The sidebar asks for the title format "[Project name] - [Short description]".

### r/opensource (407,866 members)

Allowed with conditions. Rule 2: "We encourage you to be proud of/promote your work to a degree", with fewer than about 10% of posts promotional ("it's not okay to be a website with a reddit account"). Rule 4: the repository "MUST have a LICENSE file that MUST be an OSI listed Open Source license". Rule 8: use the "Promotional" flair. Rule 6 removes "drive-by posts" and karma-farm accounts; rule 3: "All AI-generated content is low-effort and ban worthy."

### r/coolgithubprojects (146,515 members)

Allowed. Rule 5 "Self-Promotion is Okay, Selling Is Not"; rule 3 says to "clearly disclose that relationship"; rule 6 "AI is Allowed".

### r/LanguageTechnology (67,520 members)

Allowed with conditions, later. Rule 3: "Your first post cannot be your github repo" and "All linked posts from new members are auto-removed"; fewer than 10% of posts may be advertisements; "if you cannot meet a minimum level of activity, you cannot share your project." Rule 6: content "must not be obviously AI-generated".
