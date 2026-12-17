"""Report whether a string contains alphanumeric/alpha/digit/lower/
upper characters (HackerRank "String Validators").

Each check is "any character", not "all characters": the original
tested the whole string, so "abc1" wrongly reported no digits.
"""


def validators(string):
    return {
        "Alphanum": any(char.isalnum() for char in string),
        "Alpha": any(char.isalpha() for char in string),
        "Digits": any(char.isdigit() for char in string),
        "Lowercase": any(char.islower() for char in string),
        "Uppercase": any(char.isupper() for char in string),
    }


if __name__ == "__main__":
    for label, result in validators(input()).items():
        print("%s: %s" % (label, result))
