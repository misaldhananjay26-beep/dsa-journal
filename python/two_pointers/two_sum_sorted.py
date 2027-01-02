"""Two Sum II - Input Array Is Sorted (LeetCode 167).

Given a 1-indexed sorted array, return the 1-based indices of the two
numbers that add up to the target. Exactly one solution is guaranteed
for valid inputs.

Pattern: two pointers. Because the array is sorted, moving the left
pointer right increases the sum and moving the right pointer left
decreases it, so each step safely discards one candidate.

Time: O(n). Space: O(1).
"""


def two_sum_sorted(numbers, target):
    """Return [i, j] (1-based, i < j) with numbers[i-1] + numbers[j-1] == target.

    Raises ValueError if no pair exists, so callers never receive a
    silently wrong answer on invalid input.
    """
    left, right = 0, len(numbers) - 1
    while left < right:
        total = numbers[left] + numbers[right]
        if total == target:
            return [left + 1, right + 1]
        if total < target:
            left += 1
        else:
            right -= 1
    raise ValueError("no two numbers add up to the target")


if __name__ == "__main__":
    print(two_sum_sorted([2, 7, 11, 15], 9))   # [1, 2]
    print(two_sum_sorted([2, 3, 4], 6))        # [1, 3]
    print(two_sum_sorted([-1, 0], -1))         # [1, 2]
