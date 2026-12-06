#!/usr/bin/env python3
# 穴埋め: 終わったら日本語コメントは消す
# 使用可能: import random, random.*, print(), len(), sum(), round()
# 内包表記はそれぞれ1行で書く（行が長すぎる場合を除く）
import random


def data_alchemist() -> None:
    print("=== Game Data Alchemist ===")
    players = ["Alice", "bob", "Charlie", "dylan", "Emma", "Gregory",
               "john", "kevin", "Liam"]
    print(f"Initial list of players: {players}")
    capitalized = ___A___
    print(f"New list with all names capitalized: {capitalized}")
    # A: 全員の名前を capitalize したリスト（リスト内包表記）
    capitalized_only = ___B___
    print(f"New list of capitalized names only: {capitalized_only}")
    # B: もともと capitalize されている名前だけのリスト（if 付きの内包表記）
    scores = ___C___
    print(f"Score dict: {scores}")
    # C: {名前: 0〜1000 のランダムな整数} の辞書（辞書内包表記、元は capitalized）
    average = ___D___
    print(f"Score average is {round(average, 2)}")
    # D: スコアの平均
    high_scores = ___E___
    print(f"High scores: {high_scores}")
    # E: 平均より高いスコアだけの辞書（辞書内包表記 + if）
    #    ヒント: dict.items() で (キー, 値) を同時に取り出せる


if __name__ == "__main__":
    data_alchemist()
