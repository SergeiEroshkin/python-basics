"""Reverse a string. Slicing does it in O(n) without manual indexing."""


def reverse(text):
    return text[::-1]


if __name__ == "__main__":
    print(reverse("hello"))
