#!/usr/bin/env python3
# 穴埋め: 終わったら日本語コメントは消す
# 使用可能: os, sys, site, importlib, pandas, numpy
import os
import site
import sys


def in_virtual_env() -> bool:
    return ___A___
    # A: 仮想環境の中なら True。sys.prefix と sys.base_prefix の関係は？


def show_open_laboratory() -> None:
    print("LABORATORY STATUS: You are working in the open")
    print(f"Current Python: {___B___}")
    print("Virtual Environment: None detected")
    # B: いま動いている python3 本体のパス
    print("WARNING: You are in the global environment!")
    print("Every reagent you install here leaks into the whole system.")
    print("Global reagent path:")
    print(site.getsitepackages()[0])
    print("To seal the laboratory, run:")
    print("python3 -m venv lab_env")
    print("source lab_env/bin/activate # On Unix")
    print("lab_env\\Scripts\\activate # On Windows")
    print("Then run this program again.")


def show_sealed_laboratory() -> None:
    print("LABORATORY STATUS: The laboratory is sealed")
    print(f"Current Python: {sys.executable}")
    print(f"Virtual Environment: {___C___}")
    # C: 仮想環境のフォルダ名（sys.prefix の最後の部分）
    print(f"Environment Path: {sys.prefix}")
    print("SUCCESS: You are working in an isolated environment!")
    print("Safe to install reagents without affecting")
    print("the global system.")
    print("Reagent installation path:")
    print(___D___)
    # D: パッケージ（試薬）がインストールされる場所。site モジュールで取れる


if __name__ == "__main__":
    if in_virtual_env():
        show_sealed_laboratory()
    else:
        show_open_laboratory()
