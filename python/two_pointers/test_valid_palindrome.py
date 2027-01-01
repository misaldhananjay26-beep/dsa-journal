"""Tests for valid_palindrome.is_palindrome."""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from valid_palindrome import is_palindrome


def test_classic_sentence():
    assert is_palindrome("A man, a plan, a canal: Panama") is True


def test_not_palindrome():
    assert is_palindrome("race a car") is False


def test_empty_and_punctuation_only():
    assert is_palindrome("") is True
    assert is_palindrome(" .,! ") is True


def test_single_character():
    assert is_palindrome("a") is True


def test_digits_count():
    assert is_palindrome("0P") is False
    assert is_palindrome("1a1") is True


def test_case_insensitive():
    assert is_palindrome("No 'x' in Nixon") is True


if __name__ == "__main__":
    for name, fn in sorted(globals().items()):
        if name.startswith("test_"):
            fn()
            print(f"pass {name}")
    print("all tests passed")
