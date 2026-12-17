"""Print the weekday name for a date entered as: MM DD YYYY."""

import calendar

WEEKDAYS = ["MONDAY", "TUESDAY", "WEDNESDAY", "THURSDAY",
            "FRIDAY", "SATURDAY", "SUNDAY"]


def weekday_name(month, day, year):
    return WEEKDAYS[calendar.weekday(year, month, day)]


if __name__ == "__main__":
    month, day, year = map(int, input().split())
    print(weekday_name(month, day, year))
