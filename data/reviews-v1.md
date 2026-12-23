# Review sentences v1

`reviews-v1.jsonl` holds 1,200 records (600 sentences, each asked twice): real sentences from Amazon product, IMDb film and Yelp restaurant reviews, labeled liked or not liked by people. Written for the movie-review weakness: every retrained model did worse than 0.4.1 on Rotten Tomatoes, and the human mix (human-v7) holds no opinion data at all.

- **Source:** [Sentiment Labelled Sentences](https://archive.ics.uci.edu/dataset/331/sentiment+labelled+sentences) (UCI dataset 331; Kotzias and others, "From Group to Individual Labels using Deep Features", KDD 2015), CC BY 4.0 on UCI's page, checked 2026-12-23. 3,000 sentences, 500 positive and 500 negative per site, neutral ones left out by its authors.
- **Drawn:** 200 sentences per site, half positive. Each gets "Does the reviewer speak well of it?" and "Does the reviewer speak badly of it?", so exactly half the answers are yes. The wording differs from the public benchmark's question on purpose and was fixed before any scoring.
- **Clean of the tests:** none of the 3,000 sentences equals, or shares 8 words in a row with, a text of the five held-out public test sets.
- **Splits:** 970 train, 118 validation, 112 calibration, whole sentences kept together.
- **Limits:** short, clear-cut sentences; mixed opinions, the usual mistake on Rotten Tomatoes, are rare here.

Rebuild: `uv run --no-project --script data/make_reviews_v1.py --data /tmp/dg-human-data`. Train with `training/retrain.py --add data/reviews-v1.jsonl`.
