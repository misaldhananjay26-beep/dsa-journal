/**
 * Tests for contains-duplicate.js
 *
 * Run with: node javascript/arrays/contains-duplicate.test.js
 * Exits non-zero on the first failed case.
 */
const assert = require('node:assert');
const { containsDuplicate } = require('./contains-duplicate');

const cases = [
  // [input, expected, why this case matters]
  [[1, 2, 3, 1], true, 'duplicate at the end'],
  [[1, 2, 3, 4], false, 'all distinct'],
  [[], false, 'empty array has no duplicates'],
  [[7], false, 'single element'],
  [[5, 5], true, 'adjacent duplicates'],
  [[-1, 0, 1, -1], true, 'negative values repeat too'],
  [[1, 1.5, 2, 1.5], true, 'non-integer values'],
  [[0, false, '0'], false, 'Set uses strict equality: 0, false, "0" differ'],
  [[Number.NaN, Number.NaN], true, 'Set treats NaN as equal to itself'],
];

for (const [input, expected, why] of cases) {
  assert.strictEqual(
    containsDuplicate(input),
    expected,
    `containsDuplicate(${JSON.stringify(input)}) should be ${expected} (${why})`
  );
}

// The input array must not be mutated.
const original = [3, 1, 2, 1];
containsDuplicate(original);
assert.deepStrictEqual(original, [3, 1, 2, 1], 'input must stay unchanged');

console.log(`contains-duplicate: all ${cases.length + 1} checks passed`);
