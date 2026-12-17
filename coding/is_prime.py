"""Primality test by trial division up to sqrt(n): O(sqrt(n)).

The original tested every number below n, called 0/1/negatives prime,
and returned None (it only printed).
"""

import math


def is_prime(number):
    if number < 2:
        return False
    if number % 2 == 0:
        return number == 2
    for divisor in range(3, math.isqrt(number) + 1, 2):
        if number % divisor == 0:
            return False
    return True


if __name__ == "__main__":
    for value in (13, 12):
        print(value, "is prime number" if is_prime(value)
              else "is not prime number")
