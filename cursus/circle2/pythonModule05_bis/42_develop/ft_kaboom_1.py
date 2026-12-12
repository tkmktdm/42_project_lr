#!/usr/bin/env python3
# 穴埋め: 終わったら日本語コメントは消す
# 使用可能: 組み込み関数、標準型、自分で作るモジュールだけ
print("=== Kaboom 1 ===")
print("Access to alchemy/grimoire/dark_spellbook.py directly")
print("Test import now - THIS WILL RAISE AN UNCAUGHT EXCEPTION")
___A___  # noqa: E402
# A: dark_spellbook.py から dark_spell_record を直接取り込む（ここで ImportError）

print(dark_spell_record("Curse", "bats and frogs"))
