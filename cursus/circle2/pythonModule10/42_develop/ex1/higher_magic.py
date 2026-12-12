#!/usr/bin/env python3
# 穴埋め: 終わったら日本語コメントは消す
# 使用可能: callable(), Callable
# （共通: typing、collections.abc の Callable、itertools。eval / exec / global は禁止）
from collections.abc import Callable

Spell = Callable[[str, int], str]


def spell_combiner(
    spell1: Spell, spell2: Spell
) -> Callable[[str, int], tuple[str, str]]:
    # A: どちらかが呼び出せないもの（関数でない）のとき
    if ___A___:
        raise TypeError("spell_combiner needs two callable spells")

    def combined(target: str, power: int) -> tuple[str, str]:
        return ___B___

    return ___C___
        # B: 同じ引数で2つの呪文を呼び、結果をタプルにする
        # C: 中で作った関数そのものを返す（呼ばない）


def power_amplifier(base_spell: Spell, multiplier: int) -> Spell:
    def amplified(target: str, power: int) -> str:
        return ___D___
        # D: power を multiplier 倍にしてから元の呪文を呼ぶ

    return amplified


def conditional_caster(
    condition: Callable[[str, int], bool], spell: Spell
) -> Spell:
    def caster(target: str, power: int) -> str:
        # E: 条件の関数を、呪文と同じ引数で呼ぶ
        if ___E___:
            return spell(target, power)
        return "Spell fizzled"

    return caster


def spell_sequence(spells: list[Spell]) -> Callable[[str, int], list[str]]:
    def sequence(target: str, power: int) -> list[str]:
        return ___F___
        # F: 呪文を順番に全部唱えて、結果をリストにする

    return sequence


def fireball(target: str, power: int) -> str:
    return f"Fireball hits {target}"


def heal(target: str, power: int) -> str:
    return f"Heals {target}"


def power_report(target: str, power: int) -> str:
    return str(power)


def main() -> None:
    print("Testing spell combiner...")
    combined = spell_combiner(fireball, heal)
    print(f"Combined spell result: {', '.join(combined('Dragon', 10))}")
    print("Testing power amplifier...")
    amplified = power_amplifier(power_report, 3)
    print(f"Original: {power_report('Dragon', 10)}, "
          f"Amplified: {amplified('Dragon', 10)}")
    print("Testing conditional caster...")
    strong_only = conditional_caster(lambda t, p: p >= 50, fireball)
    print(f"Power 80: {strong_only('Goblin', 80)}")
    print(f"Power 20: {strong_only('Goblin', 20)}")
    print("Testing spell sequence...")
    sequence = spell_sequence([fireball, heal, power_report])
    print(f"Sequence result: {sequence('Troll', 25)}")
    print("Testing callable()...")
    print(f"callable(fireball): {callable(fireball)}")
    print(f"callable('fireball'): {callable('fireball')}")


if __name__ == "__main__":
    main()
