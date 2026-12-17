"""Check whether n is a Fibonacci number.

Generates Fibonacci numbers until reaching or passing n, which takes
O(log_phi n) steps. The original looped n times and missed 0.
"""


def is_fib(n):
    if n < 0:
        return False
    a, b = 0, 1
    while a < n:
        a, b = b, a + b
    return a == n


if __name__ == "__main__":
    print(is_fib(55))
    print(is_fib(54))
    print(is_fib(987))
