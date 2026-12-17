"""Find the most frequent character(s) in a string. O(n).

The original referenced an undefined global `s` instead of its
parameter; this version returns the result instead of only printing.
"""

from collections import Counter


def find_max_letter(string):
    """List of (character, count) pairs tied for the highest count."""
    if not string:
        return []
    counts = Counter(string)
    highest = max(counts.values())
    return [(char, count) for char, count in counts.items() if count == highest]


if __name__ == "__main__":
    for letter, count in find_max_letter("aaabbbbccccddd"):
        print(letter, count)
