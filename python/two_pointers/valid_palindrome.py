"""Valid Palindrome (two pointers).

A phrase is a palindrome if, after removing every non-alphanumeric
character and lowercasing, it reads the same forwards and backwards.

Pattern: two pointers walking in from both ends. Each pointer skips
characters that do not count, then the pair must match. This avoids
building a cleaned copy of the string.

Time: O(n) -- each character is visited at most once.
Space: O(1) -- only the two indices are stored.
"""


def is_palindrome(text: str) -> bool:
    """Return True if `text` is a palindrome ignoring case/punctuation."""
    left, right = 0, len(text) - 1
    while left < right:
        while left < right and not text[left].isalnum():
            left += 1
        while left < right and not text[right].isalnum():
            right -= 1
        if text[left].lower() != text[right].lower():
            return False
        left += 1
        right -= 1
    return True


if __name__ == "__main__":
    print(is_palindrome("A man, a plan, a canal: Panama"))  # True
    print(is_palindrome("race a car"))  # False
    print(is_palindrome(" "))  # True (empty after cleaning)
