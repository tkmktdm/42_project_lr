# 穴埋め: 終わったら日本語コメントは消す
# 使用可能: 組み込み関数、標準型、自分で作るモジュールだけ
import elements
___A___

___B___
# A: 絶対 import で alchemy/potions.py の strength_potion を取り込む
# B: 相対 import で、1つ上の alchemy/elements.py の create_air を取り込む


def lead_to_gold() -> str:
    return (
        "Recipe transmuting Lead to Gold: brew "
        f"'{create_air()}' and '{strength_potion()}' "
        f"mixed with '{elements.create_fire()}'"
    )
