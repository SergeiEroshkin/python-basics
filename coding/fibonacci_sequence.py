"""Fibonacci numbers three ways: list, iterative value, recursion.

The iterative versions are O(n). Naive recursion is exponential, so
fib_rec is memoized with lru_cache to keep it O(n) while preserving
the recursive formulation.
"""

from functools import lru_cache


def _check(n):
    if isinstance(n, bool) or not isinstance(n, int) or n < 0:
        raise ValueError("n must be a non-negative integer")


def fib(number):
    """List of Fibonacci numbers F(0) .. F(number)."""
    _check(number)
    fib_list = []
    a, b = 0, 1
    for _ in range(number + 1):
        fib_list.append(a)
        a, b = b, a + b
    return fib_list


def fibo(n):
    """The n-th Fibonacci number, computed iteratively."""
    _check(n)
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a


@lru_cache(maxsize=None)
def fib_rec(n):
    """The n-th Fibonacci number, computed recursively (memoized)."""
    _check(n)
    if n < 2:
        return n
    return fib_rec(n - 1) + fib_rec(n - 2)


if __name__ == "__main__":
    print(fib(12))
    print(fibo(12))
    print(fib_rec(12))
