# The package on npm

`npm install decisiongator` (https://www.npmjs.com/package/decisiongator, account `decisiongator`, login in `~/creds` at `passwords/npmjs.com`). First published 2026-12-28, version 0.4.1; 0.5.0 followed on 2026-12-29.

## What is different from the 1 GB packages in released/node/

- One package holds the native library, tokenizer and Node addon for all three platforms: 40 MB packed. npm turns away packages above roughly 200 MB (reported by others, no official figure found), so the 578 MB model stays out, and so does the browser build.
- `javascript/model.cjs` fetches the model on the first call, or on `npx decisiongator download`, from `DecisionGator.com/files/<version>/<platform>/model.onnx`, checks its SHA-256, and keeps it with copies of the native files in `~/.cache/decisiongator/<version>/` (`%LOCALAPPDATA%` on Windows; `DECISIONGATOR_CACHE` moves it). `DECISIONGATOR_NO_DOWNLOAD=1` turns the download off. A package that holds its model, like those in `released/node/`, never downloads.
- The native files are the released ones, unchanged. `VERSION`, `SHA256` and `BYTES` in `model.cjs` go with a release: change all three together.
- It names itself `decisiongator-npm/<version>` when it fetches the model, and that counts as the step `download` ([marketing.md](marketing.md)). Links in its README carry `?s=npm`.

## Making and testing one

1. `uv run --no-project --script code/pack_npm.py` (with `--native-from <old version>` when only the model changed) writes `tmp/npm/decisiongator-<version>.tgz`.
2. Copy it to the web host as `files/<version>/node/decisiongator-<version>-npm.tgz`; `npm install <that address>` works by itself.
3. `gh workflow run npm-package.yml -f package=<that address>` installs it on clean Linux, Mac and Windows machines and runs `javascript/test/npm-package.mjs` there. Publish only when all three pass: a version on npm can never be changed.

## Publishing

npm wants a second sign-in step for this that is a security key or passkey, which the account does not have and an agent cannot add from the VM. 0.4.1 and 0.5.0 went out with a token that skips it, deleted right afterwards. Such a token is made at npmjs.com, Access Tokens, with "Bypass two-factor authentication" and "Read and write"; the page asks for the password again. Then `npm publish <the .tgz> --access public`, and npm needs about 10 minutes to check it, showing a placeholder `0.0.0-stage` meanwhile.

**npm revokes such tokens in January 2027.** After that the way is `.github/workflows/npm-publish.yml`, which repeats the three tests and then publishes without a token. It does not work yet: npm must first be told to trust it (the package's Settings, "Trusted Publisher", GitHub Actions, `CarlFreeAiEngineer` / `DecisionGator` / `npm-publish.yml`, "Allow npm publish"), and npm lets only an account with a passkey do that (tried 2026-12-28). So before the first release after that, somebody has to add a passkey to the account once.
