#!/usr/bin/env python3
import sys


def parse_inventory(args: list[str]) -> dict[str, int]:
    inventory: dict[str, int] = {}
    for arg in args:
        try:
            name, quantity_str = arg.split(":")
        except ValueError:
            print(f"Error - invalid parameter '{arg}'")
            continue
        try:
            quantity = int(quantity_str)
        except ValueError as e:
            print(f"Quantity error for '{name}': {e}")
            continue
        if name in inventory.keys():
            print(f"Redundant item '{name}' - discarding")
            continue
        inventory.update({name: quantity})
    return inventory


def inventory_system() -> None:
    print("=== Inventory System Analysis ===")
    inventory = parse_inventory(sys.argv[1:])
    print(f"Got inventory: {inventory}")
    print(f"Item list: {list(inventory.keys())}")
    total = sum(inventory.values())
    print(f"Total quantity of the {len(inventory)} items: {total}")
    if total > 0:
        for name in inventory.keys():
            percent = round(inventory[name] / total * 100, 1)
            print(f"Item {name} represents {percent}%")
    if len(inventory) > 0:
        names = list(inventory.keys())
        most = names[0]
        least = names[0]
        for name in names:
            if inventory[name] > inventory[most]:
                most = name
            if inventory[name] < inventory[least]:
                least = name
        print(f"Item most abundant: {most} "
              f"with quantity {inventory[most]}")
        print(f"Item least abundant: {least} "
              f"with quantity {inventory[least]}")
    inventory.update({"magic_item": 1})
    print(f"Updated inventory: {inventory}")


if __name__ == "__main__":
    inventory_system()
