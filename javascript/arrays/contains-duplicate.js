/**
 * Contains Duplicate
 *
 * Given an array of numbers, return true if any value appears at
 * least twice, and false if every value is distinct.
 *
 * Approach: walk the array once, remembering values already seen in
 * a Set. The first value that is already in the set proves a
 * duplicate exists, so we can stop early instead of scanning the
 * rest of the array.
 *
 * Why not sort first? Sorting also works (duplicates end up next to
 * each other) but costs O(n log n) time and either mutates the input
 * or needs a copy. The Set approach is O(n) time and leaves the
 * input untouched, at the cost of O(n) extra memory.
 *
 * Time:  O(n) average — one Set lookup and insert per element.
 * Space: O(n) worst case — every value distinct, all stored.
 *
 * Examples:
 *   containsDuplicate([1, 2, 3, 1])    // true
 *   containsDuplicate([1, 2, 3, 4])    // false
 *   containsDuplicate([])              // false
 *   containsDuplicate([7])             // false
 */
function containsDuplicate(nums) {
  const seen = new Set();
  for (const num of nums) {
    if (seen.has(num)) {
      return true;
    }
    seen.add(num);
  }
  return false;
}

module.exports = { containsDuplicate };
