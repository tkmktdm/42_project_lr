#!/usr/bin/env python3
# 穴埋め: 終わったら日本語コメントは消す
# 使用可能: map, filter, sorted, min, max, round, sum, len
# 変換は全部 lambda で書く（def で小さい関数を作らない）
# （共通: typing、collections.abc の Callable、itertools。eval / exec / global は禁止）
from typing import Any


def artifact_sorter(artifacts: list[dict[str, Any]]) -> list[dict[str, Any]]:
    return sorted(artifacts, key=___A___,
                  reverse=___B___)
    # A: 並べ替えの基準（遺物の power）を返す lambda
    # B: 降順にする


def power_filter(
    mages: list[dict[str, Any]], min_power: int
) -> list[dict[str, Any]]:
    return list(filter(___C___, mages))
    # C: power が min_power 以上なら True を返す lambda


def spell_transformer(spells: list[str]) -> list[str]:
    return list(map(___D___, spells))
    # D: 前後に "* " と " *" を付ける lambda


def mage_stats(mages: list[dict[str, Any]]) -> dict[str, int | float]:
    if len(mages) == 0:
        return {"max_power": 0, "min_power": 0, "avg_power": 0.0}
    strongest = max(mages, key=___E___)
    # E: 比べる基準（power）を返す lambda。min の行も同じ形
    weakest = min(mages, key=lambda mage: mage["power"])
    total = sum(___F___)
    # F: 全員の power を取り出して合計する（map + lambda）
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
