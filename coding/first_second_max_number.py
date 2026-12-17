"""First and second maximum of a list in one pass. O(n).

Duplicates count separately, so [18, 18] gives (18, 18). The original
logic failed on descending input; this is the standard two-variable scan.
"""


def first_second_max(array):
    max1 = max2 = float("-inf")
    for number in array:
        if number > max1:
            max1, max2 = number, max1
        elif number > max2:
            max2 = number
    return max1, max2


if __name__ == "__main__":
    first, second = first_second_max([0, 1, 2, 3, 4, 4, 5, 12, 12, 18, 18])
    print("First number: {0}\nSecond number: {1}".format(first, second))
