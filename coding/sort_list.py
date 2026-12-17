"""Selection sort: repeatedly move the smallest element to the output.

O(n^2) comparisons; kept as a teaching exercise (built-in sorted()
uses Timsort, O(n log n)). The input list is copied, not mutated.
"""


def find_smallest(lst):
    smallest_idx = 0
    for index in range(1, len(lst)):
        if lst[index] < lst[smallest_idx]:
            smallest_idx = index
    return smallest_idx


def get_sorted(lst):
    remaining = list(lst)
    sorted_list = []
    while remaining:
        sorted_list.append(remaining.pop(find_smallest(remaining)))
    return sorted_list


if __name__ == "__main__":
    a = [9, 90, 100, 1, 3, 2, 7]
    print(find_smallest(a))
    print(get_sorted(a))
