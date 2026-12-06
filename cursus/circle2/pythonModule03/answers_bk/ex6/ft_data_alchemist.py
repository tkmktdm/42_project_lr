#!/usr/bin/env python3
import random


def data_alchemist() -> None:
    print("=== Game Data Alchemist ===")
    players = ["Alice", "bob", "Charlie", "dylan", "Emma", "Gregory",
               "john", "kevin", "Liam"]
    print(f"Initial list of players: {players}")
    capitalized = [name.capitalize() for name in players]
    print(f"New list with all names capitalized: {capitalized}")
    capitalized_only = [name for name in players if name == name.capitalize()]
    print(f"New list of capitalized names only: {capitalized_only}")
    scores = {name: random.randint(0, 1000) for name in capitalized}
    print(f"Score dict: {scores}")
    average = sum(scores.values()) / len(scores)
    print(f"Score average is {round(average, 2)}")
    high_scores = {name: score for name, score in scores.items()
                   if score > average}
    print(f"High scores: {high_scores}")


if __name__ == "__main__":
    data_alchemist()
