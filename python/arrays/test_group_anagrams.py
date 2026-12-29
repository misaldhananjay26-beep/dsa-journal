"""Tests for group_anagrams — run with: python -m pytest test_group_anagrams.py"""

from group_anagrams import group_anagrams, group_anagrams_count_key


def normalise(groups: list[list[str]]) -> list[list[str]]:
    """Sort inside and across groups so order never decides a test."""
    return sorted(sorted(group) for group in groups)


CASES = [
    (["eat", "tea", "tan", "ate", "nat", "bat"],
     [["ate", "eat", "tea"], ["bat"], ["nat", "tan"]]),
    ([""], [[""]]),
    (["a"], [["a"]]),
    (["abc", "bca", "cab", "xyz"], [["abc", "bca", "cab"], ["xyz"]]),
    (["ab", "ba", "abc"], [["ab", "ba"], ["abc"]]),
    (["", ""], [["", ""]]),
]


def test_group_anagrams() -> None:
    for words, expected in CASES:
        assert normalise(group_anagrams(words)) == normalise(expected)


def test_count_key_matches() -> None:
    for words, expected in CASES:
        assert normalise(group_anagrams_count_key(words)) == normalise(expected)
