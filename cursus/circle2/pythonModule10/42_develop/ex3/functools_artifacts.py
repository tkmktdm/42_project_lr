#!/usr/bin/env python3
# 穴埋め: 終わったら日本語コメントは消す
# 使用可能: functools, operator
# （共通: typing、collections.abc の Callable、itertools。eval / exec / global は禁止）
import functools
import operator
from collections.abc import Callable
from typing import Any


def spell_reducer(spells: list[int], operation: str) -> int:
    operations: dict[str, Callable[[int, int], int]] = {
        "add": ___A___,
        "multiply": ___B___,
        # A, B: operator モジュールの足し算 / 掛け算の関数
        "max": max,
        "min": min,
    }
    if operation not in operations:
        raise ValueError(f"Unknown operation '{operation}'")
    if len(spells) == 0:
        return 0
    return ___C___
    # C: 選んだ関数で、リストを左から1つずつ畳み込む


def partial_enchanter(
    base_enchantment: Callable[[int, str, str], str]
) -> dict[str, Callable[[str], str]]:
    return {
        "fire": ___D___,
        # D: power=50 と element="fire" を先に埋めた関数（ice / lightning も同じ形）
        "ice": functools.partial(base_enchantment, 50, "ice"),
        "lightning": functools.partial(base_enchantment, 50, "lightning"),
    }


# E: 結果を覚えておくデコレータ
___E___
def memoized_fibonacci(n: int) -> int:
    if n < 2:
        return n
    return memoized_fibonacci(n - 1) + memoized_fibonacci(n - 2)


def spell_dispatcher() -> Callable[[Any], str]:
    # F: 引数の型で呼ぶ関数を切り替えるデコレータ（これが「その他の型」用の基本になる）
    ___F___
    def cast(spell: Any) -> str:
        return "Unknown spell type"

    # G: int が来たときの関数として登録する
    ___G___
    def cast_damage(spell: int) -> str:
        return f"Damage spell: {spell} damage"

    @cast.register(str)
    def cast_enchantment(spell: str) -> str:
        return f"Enchantment: {spell}"

    @cast.register(list)
    def cast_multi(spell: list[Any]) -> str:
        return f"Multi-cast: {len(spell)} spells"

    return cast


def enchant(power: int, element: str, target: str) -> str:
    return f"{element.capitalize()} enchantment ({power}) on {target}"


def main() -> None:
    print("Testing spell reducer...")
    spells = [10, 20, 30, 40]
    print(f"Sum: {spell_reducer(spells, 'add')}")
    print(f"Product: {spell_reducer(spells, 'multiply')}")
    print(f"Max: {spell_reducer(spells, 'max')}")
    try:
        spell_reducer(spells, "divide")
    except ValueError as e:
        print(f"Error: {e}")
    print("Testing partial enchanter...")
    for enchanter in partial_enchanter(enchant).values():
        print(enchanter("Sword"))
    print("Testing memoized fibonacci...")
    for n in [0, 1, 10, 15]:
        print(f"Fib({n}): {memoized_fibonacci(n)}")
    print(memoized_fibonacci.cache_info())
    print("Testing spell dispatcher...")
    dispatcher = spell_dispatcher()
    print(dispatcher(42))
    print(dispatcher("fireball"))
    print(dispatcher(["fireball", "heal", "shield"]))
    print(dispatcher(3.14))


if __name__ == "__main__":
    main()
