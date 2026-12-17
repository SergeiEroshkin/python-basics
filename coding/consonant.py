"""Find and count the consonants in a piece of text. O(n).

The original regex [^aeiou] also matched spaces, digits and punctuation;
this version matches consonant letters only.
"""

import re
from collections import Counter

CONSONANTS = re.compile(r"[bcdfghjklmnpqrstvwxyz]", re.IGNORECASE)


def consonant(text):
    return CONSONANTS.findall(text)


def count_consonant(text):
    return dict(Counter(consonant(text)))


def main():
    user_input = input("Please Provide text: ")
    found = consonant(user_input)
    if not user_input:
        print("Text is not provided.")
    elif not found:
        print("There is no consonant.")
    else:
        print("Consonant found: %s" % " ".join(found))
        for letter, count in count_consonant(user_input).items():
            print(letter, count)


if __name__ == "__main__":
    main()
