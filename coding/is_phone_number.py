"""Validate a phone number against two accepted formats.

Accepted: "(nnn) - nnn - nnnn" or ten digits "nnnnnnnnnn". Anything
else (extra spaces, country code, letters) is rejected, as in the
original exercise. The predicate no longer prints; main() reports.
"""

import re

VALID_FORMATS = re.compile(r"^\(\d{3}\)\s-\s\d{3}\s-\s\d{4}$|^\d{10}$")


def is_phone_number(user_string):
    return bool(VALID_FORMATS.match(user_string))


def main():
    numbers_list = [
        "(123) - 123 - 1234", "1231231234", "(123) - 1234 - 123a",
        "123 - 1234 - 1234", "123123123a", "+1(123) - 123 - 1234",
        "(123)-123-1234", "123 - 123 - 1234", "(a23) - 123 - 1234",
        "(123) - 123 - 12345", "(123) - 123 - 123!", "(123)  - 123 - 1234",
        "(123) - 123 - 1234 ", " (123) - 123 - 1234", "12312312345",
        "123123123", "1231231234 ", " 1231231234", "123123123!", "",
    ]
    for number in numbers_list:
        verdict = "is a valid" if is_phone_number(number) else "not valid"
        print("%s %s phone number." % (number, verdict))


if __name__ == "__main__":
    main()
