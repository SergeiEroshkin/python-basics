"""Extract email addresses from text with a regular expression.

The pattern is intentionally simple (exercise level); fully validating
addresses per RFC 5322 needs a dedicated parser.
"""

import re
from pathlib import Path

EMAIL_REGEX = re.compile(r"[\w.+-]+@[\w-]+\.[\w.-]+")
EMAIL_LIST = Path(__file__).resolve().parent.parent / "emaillist"


def extract_email(text):
    return EMAIL_REGEX.findall(text)


if __name__ == "__main__":
    print(extract_email(EMAIL_LIST.read_text(encoding="utf-8", errors="ignore")))
