#!/usr/bin/env python3
# 穴埋め: 終わったら日本語コメントは消す
# 使用可能: 組み込み関数、標準型、自分で作るモジュールだけ
___A___

# A: alchemy パッケージを読み込む（__init__.py が実行される）
print("=== Alembic 1 ===")
print("Accessing the alchemy module using 'import alchemy'")
print(f"Testing create_air: {alchemy.create_air()}")
print("Now show that not all functions can be reached")
print("This will raise an exception!")
print("Testing the hidden create_earth: ", end="", flush=True)
print(f"{___B___}")
# B: パッケージを通して create_earth を呼ぶ（AttributeError で落ちるのが正解）
