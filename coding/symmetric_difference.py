"""Symmetric difference of two integer sets, sorted, one per line.

Input format (HackerRank): count, line of ints, count, line of ints.
The ^ operator computes the symmetric difference directly.
"""


def symmetric_difference(first, second):
    return sorted(first ^ second)


def main():
    input()  # count of first set (not needed)
    first = set(map(int, input().split()))
    input()  # count of second set (not needed)
    second = set(map(int, input().split()))
    for value in symmetric_difference(first, second):
        print(value)


if __name__ == "__main__":
    main()
