# Lines from real meetings v1

`meetings-v1.jsonl` holds 1,200 records from 750 lines that people said in research meetings, labeled by people as a question, a statement or a rhetorical question. Written for a weakness measured on 2026-12-26: without punctuation, 0.4.1 is only a little better than a word list at noticing a question, and it cannot tell a rhetorical one apart ([report](../reports/meeting-questions.md)).

- **Source:** the ICSI Meeting Recorder Dialog Act corpus (Shriberg and others, 2004), CC BY 4.0 ([license](https://groups.inf.ed.ac.uk/ami/icsi/license.shtml), checked 2026-12-26), as prepared in [MRDA-Corpus](https://github.com/NathanDuran/MRDA-Corpus) (its scripts are GPL-3.0; none of them is copied here). Changed here: lines drawn, questions added, punctuation removed from half.
- **Drawn:** 300 questions, 300 statements and 150 rhetorical questions, 4 to 60 words, from the training meetings only.
- **Asked:** "Is somebody asking something here?" (questions yes, statements no) and "Does the speaker expect a reply to this?" (questions yes, 150 statements and the rhetorical ones no). Each is as often yes as no. The wording differs from the test's on purpose.
- **Clean of the test:** no line also said in a test meeting. Not compared with the five public test sets, which hold texts, tweets, reviews, news and quiz questions, not speech.
- **Splits:** 951 train, 133 validation, 116 calibration, whole lines kept together.
- **Limits:** colleagues in meeting rooms in the early 2000s, not phone calls. What counts as rhetorical is one team's judgment, and many read like ordinary questions on paper.

Not used in training yet. Rebuild (same file every time): `uv run --no-project --script data/build_meetings.py --data FOLDER`. Train with `training/retrain.py --add data/meetings-v1.jsonl`; test with `code/meeting_questions.py`.
