# 穴埋め: 終わったら日本語コメントは消す
# 使用可能: 組み込み関数、標準型、import typing、import abc（eval / exec は禁止）
import abc

from .creature import Creature
from .creatures import Flameling, Morphagon, Pyrodon, Shiftling


class CreatureFactory(abc.ABC):
    @abc.abstractmethod
    def create_base(self) -> Creature:
        pass

    @abc.abstractmethod
    def create_evolved(self) -> Creature:
        pass


class FlameFactory(CreatureFactory):
    def create_base(self) -> Creature:
        return ___A___
        # A: Flame ファミリーの基本の実体

    def create_evolved(self) -> Creature:
        return ___B___
        # B: Flame ファミリーの進化後の実体


class TransformCreatureFactory(CreatureFactory):
    def create_base(self) -> Creature:
        return ___C___

    def create_evolved(self) -> Creature:
        return ___D___
        # C, D: 変身ファミリーの基本 / 進化後の実体。戻り値の型が Creature なのはなぜ？
