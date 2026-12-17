"""Toy word cipher: encode/decode a message and reverse the word order.

Words starting with a vowel gain the suffix "tan"; other words move
their first letter to the end and gain "est". Decoding reverses this.
It is a puzzle encoding, not real cryptography.
"""

VOWELS = set("aeiou")


def starts_with_vowel(word):
    return bool(word) and word[0].lower() in VOWELS


def encrypt(word):
    if starts_with_vowel(word):
        return word + "tan"
    return word[1:] + word[0] + "est"


def decrypt(word):
    """Return the original word, or None if the format is invalid."""
    if len(word) > 4 and word.endswith("tan") and starts_with_vowel(word):
        return word[:-3]
    if len(word) > 4 and word.endswith("est") and word[-4].lower() not in VOWELS:
        return word[-4] + word[:-4]
    print("Invalid message.")
    return None


def translate(text, mode):
    """Encrypt ('E') or decrypt ('D') text, reversing the word order."""
    if mode not in ("E", "D"):
        raise ValueError("mode must be 'E' or 'D'")
    convert = encrypt if mode == "E" else decrypt
    result = [convert(word) for word in text.split()]
    if None in result:
        return None
    return " ".join(reversed(result))


def choose_mode():
    while True:
        mode = input("Please type E to encrypt or D to decrypt a message: ")
        if mode in ("E", "D"):
            return mode
        print("Invalid choice")


def main():
    mode = choose_mode()
    result = translate(input("Please enter your message: "), mode)
    if result is not None:
        print("The secret message is: " + result)


if __name__ == "__main__":
    main()
