"""Tests for two_sum_sorted (LeetCode 167 pattern).

Run with: python -m pytest test_two_sum_sorted.py
or simply: python test_two_sum_sorted.py
"""

from two_sum_sorted import two_sum_sorted


def test_basic_pair_at_start():
    assert two_sum_sorted([2, 7, 11, 15], 9) == [1, 2]


def test_pair_at_end():
    assert two_sum_sorted([2, 3, 4], 6) == [1, 3]


def test_negative_numbers():
    assert two_sum_sorted([-1, 0], -1) == [1, 2]
    assert two_sum_sorted([-5, -3, 0, 2, 4], -1) == [1, 5]


def test_duplicates():
    assert two_sum_sorted([1, 1, 2, 3], 2) == [1, 2]


def test_large_values():
    assert two_sum_sorted([1000, 2000, 3000], 5000) == [2, 3]


def test_no_solution_raises():
    try:
        two_sum_sorted([1, 2, 3], 100)
    except ValueError:
        return
    raise AssertionError("expected ValueError when no pair exists")


if __name__ == "__main__":
    test_basic_pair_at_start()
    test_pair_at_end()
    test_negative_numbers()
    test_duplicates()
    test_large_values()
    test_no_solution_raises()
    print("all tests passed")
