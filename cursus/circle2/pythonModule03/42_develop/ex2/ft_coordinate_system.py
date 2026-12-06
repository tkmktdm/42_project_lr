#!/usr/bin/env python3
# 穴埋め: 終わったら日本語コメントは消す
# 使用可能: import math, math.sqrt(), input(), round(), print()
#   ※ len() も使えない。float() と str のメソッドは全課題で使用可
import math


def get_player_pos() -> tuple[float, float, float]:
    while True:
        line = input("Enter new coordinates as floats in format 'x,y,z': ")
        try:
            x_str, y_str, z_str = line
        except ValueError:
            print("Invalid syntax")
            get_player_pos()
        # A: line を "," で分けて x_str, y_str, z_str の3つに代入する
        #    （3つでなければ ValueError になる → len() なしで個数チェックできる）
        # B: もう一度入力させる
        try:
            text = x_str.strip()
            x = float(text)
            text = y_str.strip()
            y = float(text)
            text = z_str.strip()
            z = float(text)
        except ValueError as e:
            print(f"Error on parameter '{text}': {e}")
            continue
        return ___C___
        # C: 3つの値をタプルにして返す


def distance(
    a: tuple[float, float, float], b: tuple[float, float, float]
) -> float:
    ___D___
    x2, y2, z2 = b
    return ___E___
    # D: a を x1, y1, z1 に分解する（b と同じ書き方）
    # E: subject の距離の公式


def coordinate_system() -> None:
    print("=== Game Coordinate System ===")
    print("Get a first set of coordinates")
    first = get_player_pos()
    x, y, z = first
    print(f"Got a first tuple: {first}")
    print(f"It includes: X={x}, Y={y}, Z={z}")
    print(f"Distance to center: {round(distance(___F___, first), 4)}")
    # F: 中心 (0, 0, 0) を表すタプル（float の型ヒントに合わせる）
    print("Get a second set of coordinates")
    second = get_player_pos()
    print(
        "Distance between the 2 sets of coordinates: "
        f"{round(distance(first, second), 4)}"
    )


if __name__ == "__main__":
    try:
        coordinate_system()
    except (EOFError, KeyboardInterrupt):
        print("\nInput interrupted - exiting")
    # Ctrl-D / Ctrl-C で落ちないための保険（subject: クラッシュしないこと）
