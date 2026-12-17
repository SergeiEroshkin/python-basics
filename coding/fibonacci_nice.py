"""Print Fibonacci numbers as a growing pattern of repeated digits.

Line k shows the k-th Fibonacci number repeated k times. O(n^2)
characters are printed, so that bounds the runtime.
"""


def fib_lines(number):
    lines = []
    a, b = 0, 1
    for counter in range(1, number + 1):
        a, b = b, a + b
        lines.append(str(a) * counter)
    return lines


if __name__ == "__main__":
    for line in fib_lines(6):
        print(line)
