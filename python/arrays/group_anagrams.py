"""Group Anagrams (LeetCode 49) — Arrays & Hashing.

Pattern: canonical key. Two words are anagrams exactly when their
sorted letters match, so the sorted string is a perfect dictionary
key for grouping. A letter-count tuple is the O(n * k) alternative
when words are long; sorting is clearer while learning.

Complexity: O(n * k log k) time for n words of length k,
O(n * k) space for the groups.
"""

from collections import defaultdict


def group_anagrams(strs: list[str]) -> list[list[str]]:
    """Group words that are anagrams of each other.

    >>> sorted(map(sorted, group_anagrams(["eat", "tea", "tan", "ate", "nat", "bat"])))
    [['ate', 'eat', 'tea'], ['bat'], ['nat', 'tan']]
    >>> group_anagrams([""])
    [['']]
    >>> group_anagrams(["a"])
    [['a']]
    """
    groups: dict[str, list[str]] = defaultdict(list)
    for word in strs:
        key = "".join(sorted(word))
        groups[key].append(word)
    return list(groups.values())


def group_anagrams_count_key(strs: list[str]) -> list[list[str]]:
    """Same grouping with a 26-letter count tuple as the key.

    Avoids sorting each word: O(n * k) time. Assumes lowercase
    English letters, which the problem guarantees.
    """
    groups: dict[tuple[int, ...], list[str]] = defaultdict(list)
    for word in strs:
        counts = [0] * 26
        for ch in word:
            counts[ord(ch) - ord("a")] += 1
        groups[tuple(counts)].append(word)
    return list(groups.values())
