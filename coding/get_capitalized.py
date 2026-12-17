"""Capitalize each word in a string (HackerRank "Capitalize!").

Splitting on single spaces preserves repeated spaces. O(n).
"""


def capitalize(string):
    return " ".join(word.capitalize() for word in string.split(" "))


if __name__ == "__main__":
    print(capitalize("alan weber"))
    print(capitalize("1lan 2eber"))
