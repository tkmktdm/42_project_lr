#!/usr/bin/env python3
import random

# Many achievements, and about half of them per player, so that the
# common / unique / missing sets are rarely empty
ACHIEVEMENTS = [
    "Crafting Genius",
    "World Savior",
    "Master Explorer",
    "Collector Supreme",
    "Untouchable",
    "Boss Slayer",
    "Strategist",
    "Unstoppable",
    "Speed Runner",
    "Survivor",
    "Treasure Hunter",
    "First Steps",
    "Sharp Mind",
    "Hidden Path Finder",
    "Dragon Tamer",
    "Night Owl",
    "Lucky Charm",
    "Iron Will",
    "Sky Walker",
    "Deep Diver",
    "Monster Hunter",
    "Perfectionist",
    "Pacifist",
    "Speed Demon",
    "Puzzle Solver",
    "Legend",
    "Team Player",
    "Lone Wolf",
    "Gold Hoarder",
    "Potion Master",
    "Beast Rider",
    "Shadow Walker",
    "Fire Starter",
    "Ice Breaker",
    "Storm Chaser",
    "Quest Master",
    "Card Shark",
    "Map Maker",
    "Early Bird",
    "Completionist",
]


def gen_player_achievements() -> set[str]:
    count = random.randint(18, 21)
    return set(random.sample(ACHIEVEMENTS, count))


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
        distinct = achievements.union(distinct)
        common = achievements.intersection(common)
    print(f"All distinct achievements: {distinct}")
    print(f"Common achievements: {common}")

    for name, achievements in players:
        others: set[str] = set()
        for other_name, other in players:
            if other_name != name:
                others = others.union(other)
        print(f"Only {name} has: {achievements.difference(others)}")

    for name, achievements in players:
        missing = set(ACHIEVEMENTS).difference(achievements)
        print(f"{name} is missing: {missing}")


if __name__ == "__main__":
    achievement_tracker()
