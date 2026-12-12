# 穴埋め: 終わったら日本語コメントは消す
# 使用可能: 組み込み関数、標準型、import typing、import abc（eval / exec は禁止）
import abc


# A: 抽象クラスにする。Creature は継承しない（なぜ？）
class TransformCapability(___A___):
    def __init__(self) -> None:
        self.transformed = False

    @abc.abstractmethod
    def transform(self) -> str:
        pass

    @abc.abstractmethod
    def revert(self) -> str:
        pass
