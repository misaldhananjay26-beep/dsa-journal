"""Product of array except self.

Given a list of integers, return a list where each position holds the
product of every element except the one at that position, without using
division.

Idea: two passes. The first pass stores, at each index, the product of
everything to its left. The second pass walks from the right keeping a
running product of everything to the right, and multiplies it in.
Zeros need no special casing: a single zero makes every other position
zero while its own position keeps the product of the rest, and two
zeros make the whole answer zero.

Time: O(n). Extra space: O(1) besides the output list.
"""

from typing import List


def product_except_self(nums: List[int]) -> List[int]:
    answer = [1] * len(nums)

    left_product = 1
    for i, value in enumerate(nums):
        answer[i] = left_product
        left_product *= value

    right_product = 1
    for i in range(len(nums) - 1, -1, -1):
        answer[i] *= right_product
        right_product *= nums[i]

    return answer
