# Version 0.4.1: how often it is confidently wrong

Accuracy says how often the model is right. A program that acts on a yes only above a gate (say `p_yes >= 0.9`) needs a different number: how many wrong yeses get past that gate, and how many real yeses it leaves for a slower check. Asked for by a team in r/LLMDevs (2026-12-14) whose more accurate fine-tune let 4 times as many wrong accepts through its gate.

Measured on the 480-case held-out new test, from the predictions saved in [v4.1/v4test.json](v4.1/v4test.json) (the same run as [the 0.4.1 accuracy report](accuracy-v4.1.md)). The temperature (1.603) was fitted on a separate 244-case calibration split, not on these cases. No model was run again: `uv run --script code/wrong_accepts.py` reproduces the tables.

## Wrong accepts at a gate

| Gate | Accepted | Wrong accepts, of all | Wrong, of accepted | Yeses below the gate |
| ---: | ---: | ---: | ---: | ---: |
| 0.5 | 49.8% (239) | 4.58% (22) | 9.21% | 23 of 240 |
| 0.8 | 40.2% (193) | 1.46% (7) | 3.63% | 54 of 240 |
| 0.9 | 33.5% (161) | 0.42% (2) | 1.24% | 81 of 240 |
| 0.95 | 28.1% (135) | 0.21% (1) | 0.74% | 106 of 240 |
| 0.98 | 22.1% (106) | 0.00% (0) | 0.00% | 134 of 240 |
| 0.99 | 16.0% (77) | 0.00% (0) | 0.00% | 163 of 240 |

In plain terms: with a 0.9 gate, the model says yes on its own to a third of all cases (two thirds of the real yeses), and 2 of those 161 were wrong. The rest go to whatever slower check you already have. Zero wrong at 0.98 does not mean never: with 106 accepted, the honest bound is under about 3 in 100 of them.

## Calibration

When it says 0.8, is it right about 8 times in 10?

| p_yes | Cases | Mean p_yes | Share really yes |
| --- | ---: | ---: | ---: |
| 0.0 to 0.1 | 152 | 0.025 | 0.007 |
| 0.1 to 0.2 | 37 | 0.144 | 0.108 |
| 0.2 to 0.3 | 26 | 0.241 | 0.269 |
| 0.3 to 0.4 | 13 | 0.346 | 0.462 |
| 0.4 to 0.5 | 13 | 0.466 | 0.385 |
| 0.5 to 0.6 | 11 | 0.555 | 0.545 |
| 0.6 to 0.7 | 13 | 0.661 | 0.538 |
| 0.7 to 0.8 | 22 | 0.753 | 0.818 |
| 0.8 to 0.9 | 32 | 0.853 | 0.844 |
| 0.9 to 1.0 | 161 | 0.977 | 0.988 |

Expected calibration error 0.026 (the average gap between what it says and what is true, weighted by cases). The confident ends are slightly cautious, not overconfident: at 0.9 and above it says 0.977 and is right 0.988 of the time.

## Limits

- 480 synthetic, machine-written cases across sixteen families; no human-reviewed benchmark yet. Your own text will differ: replay a few hundred of your own decisions and set the gate from those.
- All five yes/no held-out sets together (684 cases: new, fresh, original, spam, email) give nearly the same picture: at 0.9, 34.8% accepted, 2 wrong (0.29% of all); calibration error 0.032.
- Answers near 0.5 can differ slightly between platforms (see the accuracy report); the confident ends, which these gates use, match.
