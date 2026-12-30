"""Top K Frequent Elements (LeetCode 347).

Return the k most frequent values in nums. Bucket sort by frequency
gives O(n) time: a value can appear at most len(nums) times, so the
bucket index is bounded by n and no comparison sort is needed.
"""

from collections import Counter


def top_k_frequent(nums: list[int], k: int) -> list[int]:
    """Return the k most frequent elements of nums.

    Order among equally frequent elements is unspecified.
    Raises ValueError if k is not between 1 and the number of
    distinct values.
    """
    counts = Counter(nums)
    if k < 1 or k > len(counts):
        raise ValueError("k must be between 1 and the number of distinct values")

    buckets: list[list[int]] = [[] for _ in range(len(nums) + 1)]
    for value, freq in counts.items():
        buckets[freq].append(value)

    result: list[int] = []
    for freq in range(len(buckets) - 1, 0, -1):
        for value in buckets[freq]:
            result.append(value)
            if len(result) == k:
                return result
    return result  # unreachable when k is valid
