"""Count substring occurrences, with and without overlaps.

str.count is the fast non-overlapping count. The overlapping version
advances one character at a time using str.find.
"""


def get_value(string, substring):
    """Non-overlapping occurrences."""
    if not substring:
        raise ValueError("substring must not be empty")
    return string.count(substring)


def get_overlap(string, substring):
    """Overlapping occurrences, e.g. "ooo" in "oooooo" counts 4."""
    if not substring:
        raise ValueError("substring must not be empty")
    count = 0
    start = string.find(substring)
    while start != -1:
        count += 1
        start = string.find(substring, start + 1)
    return count


if __name__ == "__main__":
    print(get_value("oooooo", "ooo"))
    print(get_overlap("oooooo", "ooo"))
