#!/usr/bin/env python3
import sys


def parse_scores(args: list[str]) -> list[int]:
    scores: list[int] = []
    for arg in args:
        try:
            i = int(arg)
            scores.append(i)
        except ValueError:
            print(f"Invalid parameter: '{arg}'")

    return scores


def score_analytics() -> None:
    print("=== Player Score Analytics ===")
    scores = parse_scores(sys.argv[1:])
    if scores == []:
        print(
            "No scores provided. "
            "Usage: python3 ft_score_analytics.py <score1> <score2> ..."
        )
        return
    total = sum(scores)
    high = max(scores)
    low = min(scores)
    print(f"Scores processed: {scores}")
    print(f"Total players: {len(scores)}")
    print(f"Total score: {total}")
    print(f"Average score: {total / len(scores)}")
    print(f"High score: {high}")
    print(f"Low score: {low}")
    print(f"Score range: {high - low}")


if __name__ == "__main__":
    score_analytics()
