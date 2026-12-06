#!/usr/bin/env python3
# 穴埋め: 終わったら日本語コメントは消す
# 使用可能: import sys, sys.argv, len(), sum(), max(), min(), print()
import sys


def parse_scores(args: list[str]) -> list[int]:
    scores: list[int] = []
    for arg in args:
        try:
            i = int(arg)
            scores.append(i)
        except ValueError:
            print(f"Invalid parameter: '{arg}'")

    # A: arg を int にしてリストに追加する。数字でなければ
    #    "Invalid parameter: 'ab'" を表示して捨てる（落ちずに次へ進む）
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
    # B, C: 正しいスコアが1つもなければメッセージを出して終わる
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
    # F: 平均。1930.0 のように小数で出るのはなぜ？


if __name__ == "__main__":
    score_analytics()
