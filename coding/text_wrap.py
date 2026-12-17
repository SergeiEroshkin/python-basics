"""Wrap a string to a given width (HackerRank "Text Wrap")."""

import textwrap


def wrap(string, width):
    return textwrap.fill(string, width)


if __name__ == "__main__":
    print(wrap(input(), int(input())))
