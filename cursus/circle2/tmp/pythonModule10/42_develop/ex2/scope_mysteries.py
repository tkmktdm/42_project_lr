#!/usr/bin/env python3
# 穴埋め: 終わったら日本語コメントは消す
# 使用可能: nonlocal（global は禁止）
# （共通: typing、collections.abc の Callable、itertools。eval / exec / global は禁止）
from collections.abc import Callable
from typing import Any


def mage_counter() -> Callable[[], int]:
    count = 0

    def counter() -> int:
        ___A___
        # A: 外側の関数の count を書き換えられるようにする
        count += 1
        return count

    return counter


def spell_accumulator(initial_power: int) -> Callable[[int], int]:
    total = initial_power

    def accumulate(amount: int) -> int:
        nonlocal total
        ___B___
        return total
        # B: 渡された量を合計に足す（この関数の上に nonlocal が必要）

    return accumulate


def enchantment_factory(enchantment_type: str) -> Callable[[str], str]:
    def enchant(item_name: str) -> str:
        return ___C___
        # C: "Flaming Sword" の形。enchantment_type はどこから来る？

    return enchant


def memory_vault() -> dict[str, Callable[..., Any]]:
    memories: dict[str, Any] = {}

    def store(key: str, value: Any) -> None:
        memories[key] = value

    def recall(key: str) -> Any:
        # D: その key が保存されているとき
        if ___D___:
            return memories[key]
        return "Memory not found"

    return ___E___
    # E: 'store' と 'recall' の関数を入れた辞書


def main() -> None:
    print("Testing mage counter...")
    counter_a = mage_counter()
    counter_b = mage_counter()
    print(f"counter_a call 1: {counter_a()}")
    print(f"counter_a call 2: {counter_a()}")
    print(f"counter_b call 1: {counter_b()}")
    print("Testing spell accumulator...")
    accumulate = spell_accumulator(100)
    print(f"Base 100, add 20: {accumulate(20)}")
    print(f"Base 100, add 30: {accumulate(30)}")
    print("Testing enchantment factory...")
    flaming = enchantment_factory("Flaming")
    frozen = enchantment_factory("Frozen")
    print(flaming("Sword"))
    print(frozen("Shield"))
    print("Testing memory vault...")
    vault = memory_vault()
    vault["store"]("secret", 42)
    print("Store 'secret' = 42")
    print(f"Recall 'secret': {vault['recall']('secret')}")
    print(f"Recall 'unknown': {vault['recall']('unknown')}")


if __name__ == "__main__":
    main()
