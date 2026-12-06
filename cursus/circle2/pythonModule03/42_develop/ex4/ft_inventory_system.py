#!/usr/bin/env python3
# 穴埋め: 終わったら日本語コメントは消す
# 使用可能: import sys, sys.argv, len(), print(), sum(), list(), round(),
#           dict.keys(), dict.values(), dict.update()
import sys


def parse_inventory(args: list[str]) -> dict[str, int]:
    inventory: dict[str, int] = {}
    for arg in args:
        try:
            ___A___
        except ValueError:
            print(f"Error - invalid parameter '{arg}'")
            continue
        # A: "sword:1" を ":" で分けて name, quantity_str に代入
        #    （"hello" のように ":" がないと ValueError → ex2 と同じ手）
        try:
            quantity = int(quantity_str)
        except ValueError as e:
            print(f"Quantity error for '{name}': {e}")
            continue
        if ___B___:
            print(f"Redundant item '{name}' - discarding")
            continue
        ___C___
        # B: name がすでに辞書にあるか
        # C: 辞書に name: quantity を追加する（使用可能リストのメソッドで）
    return inventory


def inventory_system() -> None:
    print("=== Inventory System Analysis ===")
    inventory = parse_inventory(sys.argv[1:])
    print(f"Got inventory: {inventory}")
    print(f"Item list: {___D___}")
    # D: キーの一覧を list にする
    total = ___E___
    # E: 数量の合計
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
            if ___F___:
                most = name
            if ___G___:
                least = name
        # F, G: 同数なら「先に出てきたもの」を残したい → >= と > のどちら？
        print(f"Item most abundant: {most} "
              f"with quantity {inventory[most]}")
        print(f"Item least abundant: {least} "
              f"with quantity {inventory[least]}")
    inventory.update({"magic_item": 1})
    print(f"Updated inventory: {inventory}")


if __name__ == "__main__":
    inventory_system()
