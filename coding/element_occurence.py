"""Nth element of the periodic sequence -1, -1, 0, 1, 1, 0, -1, ...

The recurrence next = previous - before_previous has period 6, so the
answer is O(1) via the cycle instead of iterating `case` times.
"""

CYCLE = (-1, -1, 0, 1, 1, 0)


def get_element(num1, num2, case):
    """Element after `case` recurrence steps starting from (num1, num2).

    Only the (-1, -1) start from the exercise uses the fixed cycle;
    other starts fall back to direct iteration.
    """
    if case < 0:
        raise ValueError("case must be non-negative")
    if (num1, num2) == (-1, -1):
        return CYCLE[(case + 1) % len(CYCLE)]
    for _ in range(case):
        num1, num2 = num2, num2 - num1
    return num2


if __name__ == "__main__":
    print([get_element(-1, -1, item) for item in range(1, 7)])
    print("Seventh number is {0}".format(get_element(-1, -1, 7)))
