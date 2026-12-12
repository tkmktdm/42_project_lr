#!/usr/bin/env python3
# 穴埋め: 終わったら日本語コメントは消す
# 使用可能: 組み込み関数、標準型、import typing、import abc（eval / exec は禁止）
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
            # A: i より後ろの相手だけ（同じ組み合わせを2回戦わせない）
            for j in ___A___:
                first, first_strategy = fighters[i]
                second, second_strategy = fighters[j]
                print("* Battle *")
                print(first.describe())
                print("vs.")
                print(second.describe())
                print("now fight!")
                ___B___
                ___C___
                # B, C: それぞれのストラテジーで行動させる（実体の種類は見ない）
    # D: ストラテジーと実体が合わなかったときの例外
    except ___D___ as e:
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
