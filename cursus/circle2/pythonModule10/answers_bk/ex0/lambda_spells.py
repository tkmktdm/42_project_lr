#!/usr/bin/env python3
from typing import Any


def artifact_sorter(artifacts: list[dict[str, Any]]) -> list[dict[str, Any]]:
    return sorted(artifacts, key=lambda artifact: artifact["power"],
                  reverse=True)


def power_filter(
    mages: list[dict[str, Any]], min_power: int
) -> list[dict[str, Any]]:
    return list(filter(lambda mage: mage["power"] >= min_power, mages))


def spell_transformer(spells: list[str]) -> list[str]:
    return list(map(lambda spell: f"* {spell} *", spells))


def mage_stats(mages: list[dict[str, Any]]) -> dict[str, int | float]:
    if len(mages) == 0:
        return {"max_power": 0, "min_power": 0, "avg_power": 0.0}
    strongest = max(mages, key=lambda mage: mage["power"])
    weakest = min(mages, key=lambda mage: mage["power"])
    total = sum(map(lambda mage: mage["power"], mages))
    return {
        "max_power": strongest["power"],
        "min_power": weakest["power"],
        "avg_power": round(total / len(mages), 2),
    }


def main() -> None:
    artifacts = [
        {"name": "Crystal Orb", "power": 85, "type": "orb"},
        {"name": "Fire Staff", "power": 92, "type": "staff"},
        {"name": "Ice Ring", "power": 60, "type": "ring"},
    ]
    mages = [
        {"name": "Merlin", "power": 95, "element": "light"},
        {"name": "Morgana", "power": 70, "element": "shadow"},
        {"name": "Gandalf", "power": 88, "element": "fire"},
        {"name": "Apprentice", "power": 12, "element": "water"},
    ]
    print("Testing artifact sorter...")
    first, second = artifact_sorter(artifacts)[:2]
    print(f"{first['name']} ({first['power']} power) comes before "
          f"{second['name']} ({second['power']} power)")
    print("Testing power filter...")
    strong = power_filter(mages, 80)
    print(f"Mages with power >= 80: {[mage['name'] for mage in strong]}")
    print("Testing spell transformer...")
    print(" ".join(spell_transformer(["fireball", "heal", "shield"])))
    print("Testing mage stats...")
    print(mage_stats(mages))


if __name__ == "__main__":
    main()
