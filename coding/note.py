"""Reverse a string with slicing. O(n)."""


def get_reversed(string):
    return string[::-1]


if __name__ == "__main__":
    print(get_reversed("Hello World"))
