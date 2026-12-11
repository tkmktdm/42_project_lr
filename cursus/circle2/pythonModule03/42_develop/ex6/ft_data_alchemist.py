#!/usr/bin/env python3
import random


def data_alchemist() -> None:
    print("=== Game Data Alchemist ===")
    players = [
        "Alice",
        "bob",
        "Charlie",
        "dylan",
        "Emma",
        "Gregory",
        "john",
        "kevin",
        "Liam",
    ]
    print(f"Initial list of players: {players}")
    capitalized = [p.capitalize() for p in players]
    print(f"New list with all names capitalized: {capitalized}")
    capitalized_only = [p for p in players if p[0].isupper()]
    print(f"New list of capitalized names only: {capitalized_only}")
    scores = {p.capitalize(): random.randrange(0, 1000) for p in players}
    print(f"Score dict: {scores}")
    average = sum(scores.values()) / len(scores.values())
    print(f"Score average is {round(average, 2)}")
    high_scores = {s: v for s, v in scores.items() if v > average}
    print(f"High scores: {high_scores}")


if __name__ == "__main__":
    data_alchemist()
