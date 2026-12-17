"""Word statistics for a text file (Pride and Prejudice excerpt).

Counts words ignoring punctuation/digits, reports the longest word and
the five most common, and writes the full sorted counts to out.txt.
Counting is O(n); the report sorts the vocabulary, O(v log v).
The original used a hard-coded absolute path and ignored its filename
argument; the default now resolves relative to this repo.
"""

import re
from collections import Counter
from pathlib import Path

DEFAULT_FILE = Path(__file__).resolve().parent.parent / "test_file" / "pride.txt"
WORD = re.compile(r"[a-z]+")


def count_words(filename):
    text = Path(filename).read_text(encoding="utf-8", errors="ignore")
    return Counter(WORD.findall(text.lower()))


def report(word_dict, output="out.txt"):
    longest = max(sorted(word_dict), key=len)
    print("The longest word is: %s" % longest)
    print("The 5 most common words are: ")
    for word, count in word_dict.most_common(5):
        print("%s: %s" % (word, count))
    with open(output, "w", encoding="utf-8") as outfile:
        for key in sorted(word_dict):
            outfile.write("%s: %s\n\n" % (key, word_dict[key]))


def main():
    report(count_words(DEFAULT_FILE))


if __name__ == "__main__":
    main()
