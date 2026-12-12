#!/usr/bin/env python3
from collections.abc import Callable

Spell = Callable[[str, int], str]


def spell_combiner(
    spell1: Spell, spell2: Spell
) -> Callable[[str, int], tuple[str, str]]:
    if not callable(spell1) or not callable(spell2):
        raise TypeError("spell_combiner needs two callable spells")

    def combined(target: str, power: int) -> tuple[str, str]:
        return (spell1(target, power), spell2(target, power))

    return combined


def power_amplifier(base_spell: Spell, multiplier: int) -> Spell:
    def amplified(target: str, power: int) -> str:
        return base_spell(target, power * multiplier)

    return amplified


def conditional_caster(
    condition: Callable[[str, int], bool], spell: Spell
) -> Spell:
    def caster(target: str, power: int) -> str:
        if condition(target, power):
            return spell(target, power)
        return "Spell fizzled"

    return caster


def spell_sequence(spells: list[Spell]) -> Callable[[str, int], list[str]]:
    def sequence(target: str, power: int) -> list[str]:
        return [spell(target, power) for spell in spells]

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
