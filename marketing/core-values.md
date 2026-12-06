# Core values: what DecisionGator believes

**Draft, 2026-12-06, written by an agent from the project's `README.md`, `USE-CASES.md` and `WRONG-ANSWER.md`. The owner sharpens it; until then nothing here is final.** This page is about what we believe, not what we make. Someone who has never seen DecisionGator should be able to love or hate every line. Why a page like this: `MarkMan/specs/principles.md`, principle 3.

## The belief

AI should be a part, not a partner. Most of what software needs from AI is a small, quiet decision, and that belongs inside the program like any other library: owned, offline, and boring.

## What follows from it

- **A decision is a function call, not a conversation.** Text and a question in, yes or no out. If you have to plead with it to answer in the right shape, it is the wrong tool.
- **Your users' words stay on your users' machine.** Sending a person's private message to another company to answer a yes/no question is a habit, not a necessity.
- **Software you depend on should not be rented.** No account, no key, no bill per call, no outage that is somebody else's. If the company in the middle disappears tomorrow, your program should not notice.
- **A wrong answer is something you can fix yourself.** Open weights, open training data, open recipes. A closed service gives you a ticket number; we give you the file to edit.
- **Say the weak spots first.** The test sets, the size, what it gets wrong: in plain numbers, before anyone asks.
- **Boring is a compliment.** Nobody runs a regex server. The best tools disappear into the program and are forgotten.

## What we honor

The programmer who ships the feature this week with the tools on their own machine, and who would rather own a small thing that works than rent a large thing that dazzles. And the person who sends back one corrected example, so everyone's next version gets it right.

## What we stand against

Turning every small decision into an API call, a bill and a privacy notice. Prompts that beg for JSON. "AI" as a subscription you can never stop paying. Models nobody can inspect or correct, sold as magic.

## Where people will disagree, and why we go there

We steer toward these arguments. They are how programmers find us, and how they get what they need to make up their own minds. State each objection at full strength, then answer from the belief.

- "Large language models are getting cheaper and better every month. A fraction of a cent per call is nothing, your time is worth more, and next year's model will beat anything small." True for many jobs. But a decision your program makes a million times a day is a dependency, and a dependency on someone else's price list, terms and servers is a risk you chose. Cheaper is not the same as yours.
- "A small model is less accurate. Ninety percent is not good enough." For some decisions it is not, and we say so. For most it beats the regular expression it replaces, it tells you how sure it is so the unsure cases can go to a person, and when it is wrong you can teach it.
- "Shipping hundreds of megabytes inside an app for a yes/no is absurd." It is large today, and we say so. A network connection, an account and a vendor are larger, just less visible.
- "Calling it 'not AI' is a dodge. It is a neural network." Yes. The point is how you use it: like a library, not like a colleague. Nobody calls a spelling checker their partner.
- "Open training data invites people to poison it." Every contributed example is reviewed, and the held-out tests show whether a change made anything worse. A closed model has the same risk; you just cannot see it.

## How to use this page

- Every post, video and note starts from one line here, not from a feature.
- When someone attacks one of these beliefs, answer in the open and by name. Do not soften the belief to end the argument.
- Features and numbers are the proof that we mean it. They come second.
- These do not change when the product, the version or the plan does. If a line here stops being true of us, fix the product or change the line, and say which.
