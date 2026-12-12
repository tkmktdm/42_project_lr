# 穴埋め: 終わったら日本語コメントは消す
# 使用可能: 組み込み関数、標準型、import typing、import abc（eval / exec は禁止）
from .capability import TransformCapability
from .creature import Creature


class Flameling(Creature):
    def __init__(self) -> None:
        super().__init__("Flameling", "Fire")

    def attack(self) -> str:
        return f"{self.name} uses Ember!"


class Pyrodon(Creature):
    def __init__(self) -> None:
        super().__init__("Pyrodon", "Fire/Flying")

    def attack(self) -> str:
        return f"{self.name} uses Flamethrower!"


# A: 実体であり、変身能力も持つ（2つ継承する）
class Shiftling(___A___):
    def __init__(self) -> None:
        ___B___
        ___C___
        # B: Creature の __init__ で名前と種類を設定する
        # C: TransformCapability の __init__ で変身状態を初期化する

    def attack(self) -> str:
        # D: 変身しているとき
        if ___D___:
            return f"{self.name} performs a boosted strike!"
        return f"{self.name} attacks normally."

    def transform(self) -> str:
        self.transformed = True
        return f"{self.name} shifts into a sharper form!"

    def revert(self) -> str:
        self.transformed = False
        return f"{self.name} returns to normal."


class Morphagon(Creature, TransformCapability):
    def __init__(self) -> None:
        Creature.__init__(self, "Morphagon", "Normal/Dragon")
        TransformCapability.__init__(self)

    def attack(self) -> str:
        if self.transformed:
            return f"{self.name} unleashes a devastating morph strike!"
        return f"{self.name} attacks normally."

    def transform(self) -> str:
        self.transformed = True
        return f"{self.name} morphs into a dragonic battle form!"

    def revert(self) -> str:
        self.transformed = False
        return f"{self.name} stabilizes its form."
