"""Print an alphabet rangoli (HackerRank-style pattern).

Each row mirrors a slice of the alphabet around its centre and is padded
with dashes. Building the output is O(size^2), which is optimal because
that is the size of the printed pattern.
"""

import string


def print_rangoli(size):
    if not 1 <= size <= 26:
        raise ValueError("size must be between 1 and 26")
    alpha = string.ascii_lowercase
    rows = []
    for i in range(size):
        s = "-".join(alpha[i:size])
        rows.append((s[::-1] + s[1:]).center(4 * size - 3, "-"))
    print("\n".join(rows[:0:-1] + rows))


if __name__ == "__main__":
    print_rangoli(5)
