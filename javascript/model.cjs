'use strict';
// Finds the folder the native library runs from. A full package holds the model itself. The one on
// npm leaves it out (578 MB): it is fetched once, checked against its SHA-256, and kept in the cache.
const fs = require('node:fs');
const os = require('node:os');
const path = require('node:path');
const { createHash } = require('node:crypto');

const VERSION = '0.5.0';
const SHA256 = '5728973609112df93f0f0cd95a1ae996383b68f8e266da1eceb693c53ca41b4b';
const BYTES = 577946966;
const FOLDERS = { 'darwin-arm64': 'macos-arm64', 'linux-x64': 'linux-x64', 'win32-x64': 'windows-x64' };
const platform = `${process.platform}-${process.arch}`;
const bundled = path.join(__dirname, 'native', platform);

function problem(message, cause) { return Object.assign(new Error(message, { cause }), { status: 2 }); } // DG_LOAD_ERROR

function cacheDirectory() {
  const base = process.env.DECISIONGATOR_CACHE
    || path.join(process.platform === 'win32' ? process.env.LOCALAPPDATA || os.homedir() : process.env.XDG_CACHE_HOME || path.join(os.homedir(), '.cache'), 'decisiongator');
  return path.join(base, VERSION, platform);
}

async function download(target, say) {
  const url = `https://DecisionGator.com/files/${VERSION}/${FOLDERS[platform]}/model.onnx`;
  const partial = `${target}.${process.pid}.part`;
  const megabytes = (n) => Math.round(n / 1e6);
  say(`DecisionGator: fetching its model once, ${megabytes(BYTES)} MB, to ${path.dirname(target)}`);
  try {
    const response = await fetch(url, { headers: { 'user-agent': `decisiongator-npm/${VERSION}` } });
    if (!response.ok) throw new Error(`HTTP ${response.status}`);
    const hash = createHash('sha256');
    let done = 0, told = 0;
    const file = await fs.promises.open(partial, 'w');
    try {
      for await (const chunk of response.body) {
        hash.update(chunk);
        await file.writeFile(chunk);
        done += chunk.length;
        if (done - told >= BYTES / 10) { told = done; say(`DecisionGator: ${megabytes(done)} of ${megabytes(BYTES)} MB`); }
      }
    } finally { await file.close(); }
    if (hash.digest('hex') !== SHA256) throw new Error(`the ${done} bytes received do not match the expected SHA-256`);
    await fs.promises.rename(partial, target);
  } catch (error) {
    await fs.promises.rm(partial, { force: true });
    throw problem(`Could not fetch the DecisionGator model from ${url}: ${error.cause?.message || error.message}`, error);
  }
}

/** The folder with the native library, tokenizer and model; fetches the model if it is not here yet. */
async function ready({ say = (line) => process.stderr.write(`${line}\n`) } = {}) {
  if (!FOLDERS[platform]) throw problem(`DecisionGator has no build for ${platform}, only for ${Object.keys(FOLDERS).join(', ')}`);
  if (fs.existsSync(path.join(bundled, 'model.onnx'))) return bundled;
  const cache = cacheDirectory();
  await fs.promises.mkdir(cache, { recursive: true });
  for (const entry of await fs.promises.readdir(bundled, { withFileTypes: true })) {
    if (!entry.isFile()) continue;
    const from = path.join(bundled, entry.name), to = path.join(cache, entry.name);
    if (fs.existsSync(to) && fs.statSync(to).size === fs.statSync(from).size) continue;
    await fs.promises.copyFile(from, `${to}.${process.pid}.part`);
    await fs.promises.rename(`${to}.${process.pid}.part`, to);
  }
  const model = path.join(cache, 'model.onnx');
  if (!fs.existsSync(model) || fs.statSync(model).size !== BYTES) {
    if (process.env.DECISIONGATOR_NO_DOWNLOAD) throw problem(`The DecisionGator model is not in ${cache}, and DECISIONGATOR_NO_DOWNLOAD is set. Run: npx decisiongator download`);
    await download(model, say);
  }
  return cache;
}

module.exports = { ready };
