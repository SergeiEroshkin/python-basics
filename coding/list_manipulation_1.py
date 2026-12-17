"""Join a list into "a, b, c, and d" form (Automate the Boring Stuff)."""

spam = ["apples", "bananas", "tofu", "cats"]


def list_to_string(my_list):
    items = [str(item) for item in my_list]
    if not items:
        return ""
    if len(items) == 1:
        return items[0]
    return ", ".join(items[:-1]) + ", and " + items[-1]


if __name__ == "__main__":
    print(list_to_string(spam))
