# Sorting messages into 15 categories, with and without training

Asked by a person in r/LLMDevs on 2026-12-22 (sorting support tickets into about 15 categories at volume). Run 2026-12-23 with the released 0.4.1 Linux wheel and `code/ticket_categories.py`; every answer is in [ticket-categories.json](ticket-categories.json). The page for readers: [website/tickets.md](../website/tickets.md).

- **Data:** the 15 banking intents of CLINC150 (`data_full.json` of clinc/oos-eval, CC BY 3.0). 150 test messages, 10 per intent, drawn with a fixed seed from the 450; labeled examples from the 1,500 training messages.
- **DecisionGator:** `choose_p(message, "What does the customer want?", 15 descriptions)`. Question and descriptions were fixed before anything was scored; no other wording was tried.
- **Baseline:** TF-IDF (one and two words) and logistic regression, `C=10`, no tuning; average of 5 random draws of the labeled examples.

| Method | Labels per category | Accuracy | Lowest and highest draw |
| --- | ---: | ---: | --- |
| TF-IDF + logistic regression | 5 | 76.4% | 74.7% to 80.0% |
| TF-IDF + logistic regression | 10 | 82.7% | 80.0% to 85.3% |
| TF-IDF + logistic regression | 20 | 86.5% | 82.7% to 89.3% |
| DecisionGator 0.4.1 | 0 | 88.7% (133 of 150) | 95% interval 82.6 to 92.8 |
| TF-IDF + logistic regression | 50 | 90.0% | 87.3% to 93.3% |
| TF-IDF + logistic regression | 100 | 91.3% | all the data, one draw |

**Gates.** At 0.9 it accepts 103 of 150 and 101 are right; at 0.95, 97 and 96; at 0.8, 108 and 106.

**Speed.** `choose` runs the model once per option, so 15 options cost 15 passes: median 1.03 seconds a message on a 12-thread 2.2 GHz Xeon (Colab) that was training two models on its GPU at the same time, against about 1.4 ms for the baseline. On the agent's loaded 6-core machine one pass took about a second. This is a real limit for many categories at volume; the baseline's scale is where a user should end up.

**Mistakes (17).** 10 are "how much is my bill" or "my last transaction" answered as "how much they spent on something"; 3 are "what is my PIN", which the data files under changing the PIN; 2 are "the latest I can pay" read as paying the bill, both confident (0.95 and 0.97).

**Caveats.** One domain and 150 messages. CLINC150 is not in 0.4.1's training data nor on the foundation model's list of training sets, but Banking77 and MASSIVE are on that list, so bank requests are familiar ground. No hosted model was run.

Reproduce: `uv run --no-project --with released/python/decisiongator-0.4.1-py3-none-linux_x86_64.whl --script code/ticket_categories.py --data /tmp/dg-clinc`.
