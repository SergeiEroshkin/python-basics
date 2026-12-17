"""Check whether a word reads the same forwards and backwards. O(n)."""


def is_palindrome(word):
    return word == word[::-1]


if __name__ == "__main__":
    print(is_palindrome("malayalam"))
    print(is_palindrome("malayalme"))
