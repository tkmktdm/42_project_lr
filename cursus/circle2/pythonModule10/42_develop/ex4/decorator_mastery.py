#!/usr/bin/env python3
# 穴埋め: 終わったら日本語コメントは消す
# 使用可能: functools.wraps, staticmethod（待ち時間に time.sleep を使ってよい）
# （共通: typing、collections.abc の Callable、itertools。eval / exec / global は禁止）
import functools
import time
from collections.abc import Callable
from typing import Any


def spell_timer(func: Callable[..., Any]) -> Callable[..., Any]:
    # A: 元の関数の名前や docstring を引き継ぐデコレータ
    ___A___
    def wrapper(*args: Any, **kwargs: Any) -> Any:
        print(f"Casting {___B___}...")
        # B: 元の関数の名前
        start = time.perf_counter()
        result = func(*args, **kwargs)
        elapsed = time.perf_counter() - start
        print(f"Spell completed in {___C___} seconds")
        # C: 小数点以下 3 桁で表示する
        return result

    return wrapper


def power_validator(
    min_power: int,
) -> Callable[[Callable[..., Any]], Callable[..., Any]]:
    def decorator(func: Callable[..., Any]) -> Callable[..., Any]:
        @functools.wraps(func)
        def wrapper(*args: Any, **kwargs: Any) -> Any:
            power = kwargs["power"] if "power" in kwargs else args[-1]
            # D: power が足りないとき
            if ___D___:
                return "Insufficient power for this spell"
            return func(*args, **kwargs)

        return wrapper

    return decorator


def retry_spell(
    max_attempts: int,
) -> Callable[[Callable[..., Any]], Callable[..., Any]]:
    def decorator(func: Callable[..., Any]) -> Callable[..., Any]:
        @functools.wraps(func)
        def wrapper(*args: Any, **kwargs: Any) -> Any:
            for attempt in range(1, max_attempts + 1):
                try:
                    return ___E___
                    # E: 元の関数を、受け取った引数のまま呼ぶ
                except Exception:
                    if attempt < max_attempts:
                        print("Spell failed, retrying... "
                              f"(attempt {attempt}/{max_attempts})")
            return f"Spell casting failed after {max_attempts} attempts"

        return wrapper

    return decorator


class MageGuild:
    # F: self を受け取らないメソッドにするデコレータ
    ___F___
    def validate_mage_name(name: str) -> bool:
        if len(name) < 3:
            return False
        return ___G___
        # G: 全部の文字が、英字かスペースなら True

    # H: power が 10 未満なら唱えさせないデコレータ（引数付き）
    ___H___
    def cast_spell(self, spell_name: str, power: int) -> str:
        return f"Successfully cast {spell_name} with {power} power"


@spell_timer
def fireball() -> str:
    time.sleep(0.1)
    return "Fireball cast!"


@retry_spell(max_attempts=3)
def unstable_spell() -> str:
    raise RuntimeError("The spell collapsed")


@retry_spell(max_attempts=3)
def stable_spell() -> str:
    return "Waaaaaaagh spelled !"


def main() -> None:
    print("Testing spell timer...")
    print(f"Result: {fireball()}")
    print("Testing retrying spell...")
    print(unstable_spell())
    print(stable_spell())
    print("Testing MageGuild...")
    print(MageGuild.validate_mage_name("Merlin the Wise"))
    print(MageGuild.validate_mage_name("X1"))
    guild = MageGuild()
    print(guild.cast_spell("Lightning", 15))
    print(guild.cast_spell("Spark", 5))


if __name__ == "__main__":
    main()
