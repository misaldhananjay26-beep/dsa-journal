"""Valid Anagram (LeetCode 242) - Python track.

Pattern: frequency counting. Two strings are anagrams when they contain the
same characters with the same counts. Counting with a dictionary is O(n)
time and O(k) space for k distinct characters, which beats sorting's
O(n log n) when the alphabet is small.

Edge cases: different lengths can never be anagrams (checked first, so the
counting loop stays simple); empty strings are anagrams of each other.
"""

from collections import Counter


def is_anagram(s: str, t: str) -> bool:
    """Return True when t is an anagram of s."""
    if len(s) != len(t):
        return False
    return Counter(s) == Counter(t)


def is_anagram_manual(s: str, t: str) -> bool:
    """Same check with an explicit count map, for interview practice."""
    if len(s) != len(t):
        return False
    counts = {}
    for ch in s:
        counts[ch] = counts.get(ch, 0) + 1
    for ch in t:
        if counts.get(ch, 0) == 0:
            return False
        counts[ch] -= 1
    return True


if __name__ == "__main__":
    assert is_anagram("anagram", "nagaram")
    assert not is_anagram("rat", "car")
    print("valid anagram: ok")
