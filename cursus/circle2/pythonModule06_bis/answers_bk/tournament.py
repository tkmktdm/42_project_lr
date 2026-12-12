#!/usr/bin/env python3
from ex3 import CreatureFactory, FlameFactory, TransformCreatureFactory
from ex4 import (
    AggressiveStrategy,
    BattleStrategy,
    NormalStrategy,
    StrategyError,
)

Opponent = tuple[CreatureFactory, BattleStrategy]


def show_opponents(opponents: list[Opponent]) -> None:
    names = [
        f"({factory.create_base().name}+{strategy.name})"
        for factory, strategy in opponents
    ]
    print("[ " + ", ".join(names) + " ]")


def battle(opponents: list[Opponent]) -> None:
    print("*** Tournament ***")
    print(f"{len(opponents)} opponents involved")
    fighters = [
        (factory.create_base(), strategy) for factory, strategy in opponents
    ]
    try:
        for i in range(len(fighters)):
            for j in range(i + 1, len(fighters)):
                first, first_strategy = fighters[i]
                second, second_strategy = fighters[j]
                print("* Battle *")
                print(first.describe())
                print("vs.")
                print(second.describe())
                print("now fight!")
                first_strategy.act(first)
                second_strategy.act(second)
    except StrategyError as e:
        print(f"Battle error, aborting tournament: {e}")


if __name__ == "__main__":
    flame = FlameFactory()
    transform = TransformCreatureFactory()
    normal = NormalStrategy()
    aggressive = AggressiveStrategy()
    tournaments: list[tuple[str, list[Opponent]]] = [
        ("basic", [(flame, normal), (transform, aggressive)]),
        ("error", [(transform, aggressive), (flame, aggressive)]),
        ("multiple", [
            (flame, normal), (transform, aggressive), (transform, normal),
        ]),
    ]
    for number, (label, opponents) in enumerate(tournaments):
        print(f"Tournament {number} ({label})")
        show_opponents(opponents)
        battle(opponents)
