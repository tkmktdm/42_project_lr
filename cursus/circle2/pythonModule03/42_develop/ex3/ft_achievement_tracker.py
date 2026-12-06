#!/usr/bin/env python3
# 穴埋め: 終わったら日本語コメントは消す
# 使用可能: len(), print(), import random, random.*, set(), set.union(),
#           set.intersection(), set.difference()
import random

# Many achievements, and about half of them per player, so that the
# common / unique / missing sets are rarely empty
ACHIEVEMENTS = [
    "Crafting Genius", "World Savior", "Master Explorer", "Collector Supreme",
    "Untouchable", "Boss Slayer", "Strategist", "Unstoppable",
    "Speed Runner", "Survivor", "Treasure Hunter", "First Steps",
    "Sharp Mind", "Hidden Path Finder", "Dragon Tamer", "Night Owl",
    "Lucky Charm", "Iron Will", "Sky Walker", "Deep Diver",
    "Monster Hunter", "Perfectionist", "Pacifist", "Speed Demon",
    "Puzzle Solver", "Legend", "Team Player", "Lone Wolf",
    "Gold Hoarder", "Potion Master", "Beast Rider", "Shadow Walker",
    "Fire Starter", "Ice Breaker", "Storm Chaser", "Quest Master",
    "Card Shark", "Map Maker", "Early Bird", "Completionist",
]


def gen_player_achievements() -> set[str]:
    count = random.randint(18, 21)
    return ___A___
    # A: ACHIEVEMENTS から count 個を重複なしでランダムに選び、set にする
    #    ヒント: random.sample


def achievement_tracker() -> None:
    print("=== Achievement Tracker System ===")
    players: list[tuple[str, set[str]]] = []
    for name in ["Alice", "Bob", "Charlie", "Dylan"]:
        players.append((name, gen_player_achievements()))
    for name, achievements in players:
        print(f"Player {name}: {achievements}")

    distinct: set[str] = set()
    common = set(ACHIEVEMENTS)
    for name, achievements in players:
        distinct = ___B___
        common = ___C___
    # B: 誰か1人でも持っている実績（和集合）
    # C: 全員が持っている実績（積集合）
    print(f"All distinct achievements: {distinct}")
    print(f"Common achievements: {common}")

    for name, achievements in players:
        others: set[str] = set()
        for other_name, other in players:
            if other_name != name:
                others = others.union(other)
        print(f"Only {name} has: {___D___}")
    # D: 自分の実績から、他の全員の実績を引いたもの（差集合）

    for name, achievements in players:
        missing = ___E___
        print(f"{name} is missing: {missing}")
    # E: 全実績のうち、自分が持っていないもの


if __name__ == "__main__":
    achievement_tracker()
