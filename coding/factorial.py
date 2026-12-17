"""Factorial by recursion: n! = n * (n-1)!.

O(n) time and O(n) call stack; the loop versions avoid the stack limit.
Invalid input raises instead of printing and returning None.
"""


def factorial(n):
    if isinstance(n, bool) or not isinstance(n, int):
        raise TypeError("factorial requires an integer, got %r" % (n,))
    if n < 0:
        raise ValueError("factorial does not exist for negative numbers")
    if n in (0, 1):
        return 1
    return n * factorial(n - 1)


if __name__ == "__main__":
    for value in (4, 1, 0, "string", 2.0, -2):
        try:
            print(factorial(value))
        except (TypeError, ValueError) as error:
            print(error)
