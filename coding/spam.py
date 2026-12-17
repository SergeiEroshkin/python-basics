"""Spam classifier: share of unique words that are spam trigger words.

Indicator = unique spam words / unique words, rounded to 2 decimals;
above 0.10 the message is SPAM. Words are tokenized on non-letters so
"free!" still counts, and empty text no longer divides by zero.
"""

import re

SPAM_WORDS = {
    "opportunity", "inheritance", "money", "rich", "dictator",
    "discount", "save", "free", "offer", "credit",
    "loan", "winner", "warranty", "lifetime", "medicine",
    "claim", "now", "urgent", "expire", "top",
    "plan", "prize", "congratulations", "help", "widow",
}


def spam_indicator(text):
    unique_words = set(re.findall(r"[a-z]+", text.lower()))
    if not unique_words:
        return 0.0
    spam_count = len(unique_words & SPAM_WORDS)
    return round(spam_count / len(unique_words), 2)


def classify(indicator):
    return "This message is: SPAM" if indicator > 0.10 else "This message is: HAM"


def main():
    message = input("Please enter your message: ")
    indicator = spam_indicator(message)
    print("SPAM indicator: %s" % indicator)
    print(classify(indicator))


if __name__ == "__main__":
    main()
