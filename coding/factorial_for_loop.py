"""Factorial with a for loop. O(n) time, O(1) extra space."""


def factorial(n):
    if isinstance(n, bool) or not isinstance(n, int):
        raise TypeError("factorial requires an integer, got %r" % (n,))
    if n < 0:
        raise ValueError("factorial does not exist for negative numbers")
    total = 1
    for integer in range(2, n + 1):
        total *= integer
    return total


if __name__ == "__main__":
    for value in (1, 4, 0, 1.0, "string", -2):
        try:
            print(factorial(value))
        except (TypeError, ValueError) as error:
            print(error)
