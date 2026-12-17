"""Second largest number in a line of space-separated integers.

Single pass, O(n). Duplicates count: for "5 5 4" the answer is 5.
The original never updated the runner-up for descending input.
"""


def second_largest(nums):
    max1 = max2 = float("-inf")
    for num in nums:
        if num > max1:
            max1, max2 = num, max1
        elif num > max2:
            max2 = num
    return max2


if __name__ == "__main__":
    print(second_largest(map(int, input().split())))
