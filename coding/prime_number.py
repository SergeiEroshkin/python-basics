"""List all primes up to n with the sieve of Eratosthenes.

O(n log log n), much faster than the original trial division of every
number by every smaller number.
"""


def prime(n):
    if n < 2:
        return []
    is_prime = bytearray(b"\x01") * (n + 1)
    is_prime[0:2] = b"\x00\x00"
    for candidate in range(2, int(n ** 0.5) + 1):
        if is_prime[candidate]:
            step = candidate
            start = candidate * candidate
            is_prime[start:n + 1:step] = b"\x00" * ((n - start) // step + 1)
    return [number for number, flag in enumerate(is_prime) if flag]


if __name__ == "__main__":
    print(prime(23))
    print(prime(46))
