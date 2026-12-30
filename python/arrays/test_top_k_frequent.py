"""Tests for top_k_frequent. Run with: python -m pytest test_top_k_frequent.py"""

import pytest

from top_k_frequent import top_k_frequent


def test_basic():
    assert sorted(top_k_frequent([1, 1, 1, 2, 2, 3], 2)) == [1, 2]


def test_single_element():
    assert top_k_frequent([1], 1) == [1]


def test_all_distinct():
    result = top_k_frequent([4, 5, 6], 3)
    assert sorted(result) == [4, 5, 6]


def test_negative_numbers():
    assert sorted(top_k_frequent([-1, -1, -2], 1)) == [-1]


def test_invalid_k():
    with pytest.raises(ValueError):
        top_k_frequent([1, 2], 3)
    with pytest.raises(ValueError):
        top_k_frequent([1, 2], 0)
