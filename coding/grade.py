"""Compute a letter grade from entered component grades.

Grades are entered until "end". With 4 or more grades the single lowest
grade is dropped; the average of the rest (rounded to 1 decimal) maps
to A/B/C/D/F at 90/80/70/60. The original dropped grades until only
three remained and never reported the dropped grade.
"""


def letter_grade(average):
    for cutoff, letter in ((90, "A"), (80, "B"), (70, "C"), (60, "D")):
        if average >= cutoff:
            return letter
    return "F"


def summarize(grades):
    """Return (dropped_grade_or_None, rounded_average, remaining_grades)."""
    remaining = list(grades)
    dropped = None
    if len(remaining) >= 4:
        dropped = min(remaining)
        remaining.remove(dropped)
    average = round(sum(remaining) / len(remaining), 1)
    return dropped, average, remaining


def main():
    grades = []
    while True:
        user_input = input("Please Enter Grade: ")
        if not user_input or user_input == "end":
            break
        grades.append(float(user_input))
    if not grades:
        print("No grades entered.")
        return
    dropped, average, remaining = summarize(grades)
    if dropped is not None:
        print("Dropped grade: " + str(dropped))
    print("Course average " + str(average))
    print("Letter Grade: " + letter_grade(average))
    print("Based on following grades: \n" + "\n".join(map(str, remaining)))


if __name__ == "__main__":
    main()
