#!/usr/bin/env python3
# 穴埋め: 終わったら日本語コメントは消す
# 使用可能: import sys, sys.argv, len(), print()   ※ range() は使えない
import sys


def command_quest() -> None:
    print("=== Command Quest ===")
    print(f"Program name: {sys.argv[0]}")
    args = sys.argv[1:]
    # A: sys.argv からプログラム名（先頭）を除いたリスト。C の argv[1] 以降に相当
    if args == []:
        print("No arguments provided!")
    else:
        print(f"Arguments received: {len(args)}")
        number = 1
        for arg in args:
            print(f"Argument {number}: {arg}")
            number += 1
    # B: 引数が1つもないときの条件
    print(f"Total arguments: {len(sys.argv)}")
    # C: プログラム名も含めた個数


if __name__ == "__main__":
    command_quest()
