"""Print a grid transposed, revealing the picture (Automate the
Boring Stuff). zip(*grid) transposes rows into columns in O(rows*cols).
"""

grid = [
    [".", ".", ".", ".", ".", "."],
    [".", "O", "O", ".", ".", "."],
    ["O", "O", "O", "O", ".", "."],
    ["O", "O", "O", "O", "O", "."],
    [".", "O", "O", "O", "O", "O"],
    ["O", "O", "O", "O", "O", "."],
    ["O", "O", "O", "O", ".", "."],
    [".", "O", "O", ".", ".", "."],
    [".", ".", ".", ".", ".", "."],
]


def render(grid):
    return "\n".join("".join(column) for column in zip(*grid))


if __name__ == "__main__":
    print(render(grid))
