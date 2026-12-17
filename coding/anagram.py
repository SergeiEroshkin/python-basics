"""Check whether two strings are anagrams of each other.

Counting characters with Counter is O(n); the original sorted both
strings, which is O(n log n). Comparison is case-sensitive.
"""

from collections import Counter


def anagram(string1, string2):
    return len(string1) == len(string2) and Counter(string1) == Counter(string2)


if __name__ == "__main__":
    a = "Hello,World"
    print(anagram(a, a[::-1]))
    print(anagram(a, "World,Helli"))
