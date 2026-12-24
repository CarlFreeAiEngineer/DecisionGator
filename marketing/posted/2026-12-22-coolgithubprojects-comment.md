Posted 2026-12-24 by the agent from u/DecisionGator, at the owner's word (request 30: "Please post this yourself without my help"), words exactly as below, under his post of 12-21: https://www.reddit.com/r/coolgithubprojects/comments/1yq9grx/your_code_needs_one_bit_from_a_customers_sentence/19um1yewl62v4/

I made this one. It is free and open source, nothing for sale.

What it is for: say you run a barber shop, and a customer texts "do you have anything open this week?" Your program needs one bit out of that: booking request, yes or no? The usual way is to send a stranger's words to someone else's server, and then beg for valid JSON.

So this is a library file and a function call: `is_yes(text, "Is this person asking for an appointment?")`. It runs on your own CPU, from Python, Java, JavaScript, C#, C, Rust or Go.

The part that nearly sank it: the model was 872 MB. Plain 8-bit got it small and dropped accuracy to 56%, a coin toss with extra steps. Mixing 4-bit and 8-bit by layer brought it to 578 MB at 90.6%.

Where it is weak, before you find it: that 90.6% is on synthetic tests. On text labeled by people it gets 95.8% on SMS spam, 91.2% on movie reviews and 79.4% on offensive tweets, and it is poor at arithmetic.

You can try it on your own sentence in the browser, and what you type stays in the page: https://DecisionGator.com/try.html?s=r-coolgithub

What sentence breaks it? Those are the ones I want.

(AI tools helped with the code and with this comment.)
