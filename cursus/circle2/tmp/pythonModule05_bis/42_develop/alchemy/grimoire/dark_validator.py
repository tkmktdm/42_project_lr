# 穴埋め: 終わったら日本語コメントは消す
# 使用可能: 組み込み関数、標準型、自分で作るモジュールだけ
___A___
# A: わざと素朴に、ファイルの先頭で dark_spellbook から許可リストの関数を取り込む
#    （dark_spellbook も先頭でこのファイルを import している → 循環して爆発する）


def validate_ingredients(ingredients: str) -> str:
    lowered = ingredients.lower()
    for allowed in dark_spell_allowed_ingredients():
        if allowed in lowered:
            return f"{ingredients} - VALID"
    return f"{ingredients} - INVALID"
