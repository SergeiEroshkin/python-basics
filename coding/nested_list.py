"""Names of students with the second-lowest grade (HackerRank).

Input: N, then N pairs of name/grade lines. Names are printed in
alphabetical order. O(n log n) for the final sort.
"""


def second_lowest_names(students):
    grades = sorted({grade for _, grade in students})
    if len(grades) < 2:
        return []
    second = grades[1]
    return sorted(name for name, grade in students if grade == second)


def main():
    students = []
    for _ in range(int(input())):
        name = input()
        marks = float(input())
        students.append((name, marks))
    for name in second_lowest_names(students):
        print(name)


if __name__ == "__main__":
    main()
