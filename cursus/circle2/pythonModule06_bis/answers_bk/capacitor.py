#!/usr/bin/env python3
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
        if isinstance(creature, TransformCapability):
            print(creature.transform())
            print(creature.attack())
            print(creature.revert())
