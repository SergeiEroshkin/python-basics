"""Add loot to an inventory dictionary and display it. O(n)."""

dragon_loot = ["gold coin", "dagger", "gold coin", "gold coin", "ruby"]
inv = {"gold coin": 42, "rope": 1}


def add_to_inventory(inventory, added_items):
    for item in added_items:
        inventory[item] = inventory.get(item, 0) + 1
    return inventory


def display_inventory(inventory):
    print("*** Inventory ***")
    for key, value in inventory.items():
        print(key, value)
    return "Total number of items is %s." % sum(inventory.values())


if __name__ == "__main__":
    print(display_inventory(add_to_inventory(dict(inv), dragon_loot)))
