# 穴埋め: 終わったら日本語コメントは消す
# 使用可能: 組み込み関数、標準型、自分で作るモジュールだけ
from .light_validator import validate_ingredients


def light_spell_allowed_ingredients() -> list[str]:
    return ["earth", "air", "fire", "water"]


def light_spell_record(spell_name: str, ingredients: str) -> str:
    result = validate_ingredients(ingredients)
    # A: 検証結果が VALID のとき。"VALID" in result だとダメな理由は？
    if ___A___:
        return f"Spell recorded: {spell_name} ({result})"
    return f"Spell rejected: {spell_name} ({result})"
