"""Follow the Collatz sequence from a positive integer down to 1.

Even numbers are halved, odd numbers map to 3n + 1. Termination is
conjectured but unproven in general; runtime is the sequence length.
"""


def collatz(number):
    if not isinstance(number, int) or number < 1:
        raise ValueError("number must be a positive integer")
    while number != 1:
        number = number // 2 if number % 2 == 0 else 3 * number + 1
    return number


if __name__ == "__main__":
    print(collatz(int(input("Please enter number: "))))
