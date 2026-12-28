// Run in a folder where the packed npm package is installed: node npm-package.mjs
import assert from 'node:assert/strict';
import { createRequire } from 'node:module';
import { isYes, isYesP, choose, chooseP, DecisionGatorError } from 'decisiongator';
assert.equal(createRequire(import.meta.url)('decisiongator').isYes, isYes);
const began = Date.now();
const ask = 'Is this person asking for an appointment?';
assert.equal(await isYes('Any chance I could come in next Tuesday?', ask), true);
const first = Date.now();
assert.equal(await isYes('Thanks, the haircut was great.', ask), false);
const second = Date.now();
assert.ok(await isYesP('Any chance I could come in next Tuesday?', ask) > 0.9);
const teams = ['billing', 'technical support', 'sales'];
assert.equal(await choose("My card was charged twice for last month's invoice.", 'Which team should handle this message?', teams), 0);
assert.equal((await chooseP('Any chance I could get a discount if we buy 50 licenses?', 'Which team should handle this message?', teams))[0].index, 2);
await assert.rejects(isYes('word '.repeat(400), ask), (e) => e instanceof DecisionGatorError && e.code === 'DG_INPUT_TOO_LONG');
await assert.rejects(isYes('', ask), { code: 'DG_INVALID_ARGUMENT' });
console.log(`${process.platform}-${process.arch}, Node ${process.version}: all ok; first answer ${first - began} ms, second ${second - first} ms`);
