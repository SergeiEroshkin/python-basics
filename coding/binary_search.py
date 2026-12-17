"""Binary search in a sorted sequence; returns the index or None.

Runs in O(log n). The original searched by value instead of by index,
so it only worked for the list range(101); this version works for any
sorted sequence.
"""


def binary_search(my_list, item):
    low, high = 0, len(my_list) - 1
    while low <= high:
        mid = (low + high) // 2
        if my_list[mid] == item:
            return mid
        if my_list[mid] > item:
            high = mid - 1
        else:
            low = mid + 1
    return None


if __name__ == "__main__":
    numbers = list(range(101))
    print("Positive Test:", binary_search(numbers, 67))
    print("None Test:", binary_search(numbers, 101))
