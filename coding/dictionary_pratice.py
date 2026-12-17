"""Display an inventory dictionary and its total item count. O(n).

(Filename keeps the original spelling "pratice".)
"""

stuff = {"rope": 1, "torch": 6, "gold coin": 42, "dagger": 1, "arrow": 12}


def display_inventory(inventory):
    print("Inventory: ")
    for key, value in inventory.items():
        print(key, value)
    return "Total number of Items: {0}".format(sum(inventory.values()))


if __name__ == "__main__":
    print(display_inventory(stuff))
