"""Find the vowels in a piece of text. O(n)."""

import re

VOWELS = re.compile(r"[aeiou]", re.IGNORECASE)


def vowel(text):
    return VOWELS.findall(text)


def main():
    request = input("Please Provide text: ")
    if not request:
        print("Text is not provided")
    elif not vowel(request):
        print("There is no vowel")
    else:
        print(vowel(request))


if __name__ == "__main__":
    main()
