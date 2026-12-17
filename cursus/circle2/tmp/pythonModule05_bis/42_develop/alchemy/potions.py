# 穴埋め: 終わったら日本語コメントは消す
# 使用可能: 組み込み関数、標準型、自分で作るモジュールだけ
___A___

___B___
# A: パッケージの外（ルート）の elements.py を読み込む（fire と water）
# B: 同じパッケージの elements.py から earth と air を取り込む（相対 import）


def healing_potion() -> str:
    return (
        f"Healing potion brewed with '{create_earth()}' and '{create_air()}'"
    )


def strength_potion() -> str:
    return (
        "Strength potion brewed with "
        f"'{elements.create_fire()}' and '{elements.create_water()}'"
    )
