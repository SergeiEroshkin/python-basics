"""Split a string on whitespace and rejoin with dashes. O(n)."""


def split_join(string):
    return "-".join(string.split())


if __name__ == "__main__":
    print(split_join("hello world"))
