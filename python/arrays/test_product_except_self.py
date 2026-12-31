"""Tests for product_except_self."""

from product_except_self import product_except_self


def test_basic():
    assert product_except_self([1, 2, 3, 4]) == [24, 12, 8, 6]


def test_with_negatives():
    assert product_except_self([-1, 1, 0, -3, 3]) == [0, 0, 9, 0, 0]


def test_single_zero():
    assert product_except_self([2, 0, 5]) == [0, 10, 0]


def test_two_zeros():
    assert product_except_self([0, 4, 0, 7]) == [0, 0, 0, 0]


def test_two_elements():
    assert product_except_self([3, 7]) == [7, 3]


def test_all_ones():
    assert product_except_self([1, 1, 1]) == [1, 1, 1]
