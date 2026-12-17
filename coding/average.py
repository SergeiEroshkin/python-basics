"""Average of numbers given as one space-separated string. O(n)."""


def average_num(heights):
    values = [float(value) for value in heights.split()]
    if not values:
        raise ValueError("at least one number is required")
    return sum(values) / len(values)


if __name__ == "__main__":
    print(average_num("1 2 3 4 5 6 7 8"))
