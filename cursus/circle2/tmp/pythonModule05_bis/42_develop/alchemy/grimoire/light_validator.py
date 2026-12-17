# 穴埋め: 終わったら日本語コメントは消す
# 使用可能: 組み込み関数、標準型、自分で作るモジュールだけ
def validate_ingredients(ingredients: str) -> str:
    ___A___
    # A: light_spellbook から許可リストの関数を取り込む。
    #    ファイルの先頭ではなく関数の中に書くのはなぜ？（闇版と比べる）

    lowered = ingredients.lower()
    for allowed in light_spell_allowed_ingredients():
        if allowed in lowered:
            return f"{ingredients} - VALID"
    return f"{ingredients} - INVALID"
