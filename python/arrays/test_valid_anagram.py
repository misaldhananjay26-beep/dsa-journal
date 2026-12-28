"""Tests for valid_anagram. Run with: python -m pytest or plain python."""

from valid_anagram import is_anagram, is_anagram_manual

CASES = [
    ("anagram", "nagaram", True),
    ("rat", "car", False),
    ("", "", True),
    ("a", "a", True),
    ("a", "b", False),
    ("ab", "a", False),          # different lengths
    ("listen", "silent", True),
    ("aacc", "ccac", False),     # same letters, different counts
    ("ABC", "abc", False),       # case sensitive, as in the problem
]


def test_is_anagram():
    for s, t, expected in CASES:
        assert is_anagram(s, t) is expected, (s, t)


def test_is_anagram_manual():
    for s, t, expected in CASES:
        assert is_anagram_manual(s, t) is expected, (s, t)


if __name__ == "__main__":
    test_is_anagram()
    test_is_anagram_manual()
    print(f"valid anagram tests: {len(CASES)} cases passed for both versions")
