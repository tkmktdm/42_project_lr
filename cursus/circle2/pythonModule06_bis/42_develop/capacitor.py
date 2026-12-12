#!/usr/bin/env python3
# 穴埋め: 終わったら日本語コメントは消す
# 使用可能: 組み込み関数、標準型、import typing、import abc（eval / exec は禁止）
from ex3 import TransformCreatureFactory
from ex3.capability import TransformCapability

if __name__ == "__main__":
    print("Testing Creature with transform capability")
    factory = TransformCreatureFactory()
    creatures = [
        ("base", factory.create_base()),
        ("evolved", factory.create_evolved()),
    ]
    for label, creature in creatures:
        print(f"{label}:")
        print(creature.describe())
        print(creature.attack())
        # A: 変身能力を持っているか（クラス名ではなく能力で判断する）
        if ___A___:
            print(creature.transform())
            print(creature.attack())
            print(creature.revert())
