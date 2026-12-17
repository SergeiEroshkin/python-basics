"""Print a table with each column right-aligned to its widest cell
(Automate the Boring Stuff). The original right-aligned whole lines,
so columns did not line up.
"""

table_data = [
    ["apples", "oranges", "cherries", "banana"],
    ["Alice", "Bob", "Carol", "David"],
    ["dogs", "cats", "moose", "goose"],
]


def print_table(table):
    widths = [max(len(cell) for cell in column) for column in table]
    for row in zip(*table):
        print(" ".join(cell.rjust(width) for cell, width in zip(row, widths)))


if __name__ == "__main__":
    print_table(table_data)
