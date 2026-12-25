# Questions about pieces of real contracts, short and long (contracts-v1)

`contracts-v1-train.jsonl` (1,596 records) and `contracts-v1-test.jsonl` (320) are built by `build_contracts.py` from [ContractNLI](https://stanfordnlp.github.io/contract-nli/) (Yuta Koreeda and Christopher D. Manning, 2021; license CC BY 4.0, changed here: cut into pieces, questions reworded). In 607 non-disclosure agreements people marked, for 17 statements, whether the contract says so, says the opposite, or does not mention it, and which sentences show it.

**What it is for.** The model reads at most 256 tokens (about 190 words), and [simply raising that](../reports/longer-input.md) did badly on hard questions, but there length and difficulty were mixed. Here every case comes twice: a piece of up to 200 tokens and one of 300 to 440 around the same proof. The question and the right answer are the same; only the amount to read differs.

- **Yes:** the contract says so, and the proving sentences are inside both pieces.
- **No:** the contract says the opposite (proof inside; 31 of the 80 test cases, 124 of 399 for training), or never mentions it. For the second kind the piece is the one that shares most words with the question, so it is not an easy random one.
- Sixteen plain questions, written before anything was scored; as many yes as no cases for each, so the question alone gives nothing away. The seventeenth statement ("only technical information") was left out as too rarely true.
- Test contracts are never in training (the data set's own split). No passage is used twice, and none from the test is in training (contracts copy each other). In the training file whole contracts are split 80/10/10 into train, validation and calibration.
- The base model was not trained on ContractNLI (it is not in its author's [list](https://github.com/MoritzLaurer/zeroshot-classifier/blob/7f82e4ab88d7aa82a4776f161b368cc9fa778001/v1_human_data/datasets_overview.csv)).

Scored with `code/contracts_test.py`. Not used in training yet; that needs `training/retrain.py --max-tokens 512 --add data/contracts-v1-train.jsonl`. Weak point: one kind of document (NDAs), and the short piece can miss a second sentence elsewhere in the contract that bears on the question.

Rebuild (same files every time): `uv run --no-project --script data/build_contracts.py --data FOLDER --tokenizer released/web/tokenizer.json`
