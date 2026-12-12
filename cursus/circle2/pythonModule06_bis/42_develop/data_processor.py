#!/usr/bin/env python3
# 穴埋め: 終わったら日本語コメントは消す
# 使用可能: 組み込み関数、標準型、import typing、import abc（eval / exec は禁止）
import abc
import typing


# A: 抽象基底クラスにする（abc モジュールのクラスを継承）
class DataProcessor(___A___):
    def __init__(self, name: str) -> None:
        self.name = name
        self._data: list[tuple[int, str]] = []
        self._count = 0

    # B: 子クラスで必ずオーバーライドさせる印（デコレータ）
    ___B___
    def validate(self, data: typing.Any) -> bool:
        pass

    @abc.abstractmethod
    def ingest(self, data: typing.Any) -> None:
        pass

    def _store(self, value: str) -> None:
        self._data.append((self._count, value))
        self._count += 1

    def output(self) -> tuple[int, str]:
        return ___C___
        # C: 一番古いデータ（先頭）を取り出して、リストから消す

    def total(self) -> int:
        return self._count

    def remaining(self) -> int:
        return len(self._data)


def is_number(value: typing.Any) -> bool:
    return isinstance(value, (int, float)) and not isinstance(value, bool)


class NumericProcessor(DataProcessor):
    def __init__(self) -> None:
        super().__init__("Numeric Processor")

    def validate(self, data: typing.Any) -> bool:
        if isinstance(data, list):
            return all(is_number(item) for item in data)
        return is_number(data)

    # D: 受け付ける型（int、float、その2つが混ざったリスト）
    def ingest(self, data: ___D___) -> None:
        if not self.validate(data):
            raise ___E___
            # E: 検証しないで不正なデータが来たときの例外（メッセージは実行例どおり）
        items = data if isinstance(data, list) else [data]
        for item in items:
            self._store(str(item))


class TextProcessor(DataProcessor):
    def __init__(self) -> None:
        super().__init__("Text Processor")

    def validate(self, data: typing.Any) -> bool:
        if isinstance(data, list):
            return ___F___
            # F: リストの要素が全部 str なら True
        return isinstance(data, str)

    def ingest(self, data: str | list[str]) -> None:
        if not self.validate(data):
            raise ValueError("Improper text data")
        items = data if isinstance(data, list) else [data]
        for item in items:
            self._store(item)


def is_log(value: typing.Any) -> bool:
    if not isinstance(value, dict):
        return False
    return all(
        isinstance(key, str) and isinstance(item, str)
        for key, item in value.items()
    )


class LogProcessor(DataProcessor):
    def __init__(self) -> None:
        super().__init__("Log Processor")

    def validate(self, data: typing.Any) -> bool:
        if isinstance(data, list):
            return all(is_log(item) for item in data)
        return is_log(data)

    def ingest(self, data: dict[str, str] | list[dict[str, str]]) -> None:
        if not self.validate(data):
            raise ValueError("Improper log data")
        items = data if isinstance(data, list) else [data]
        for item in items:
            self._store(___G___)
            # G: 辞書の値を ": " でつないだ文字列（例: "NOTICE: Connection to server"）


def extract(processor: DataProcessor, label: str, count: int) -> None:
    plural = "value" if count == 1 else "values"
    print(f"Extracting {count} {plural}...")
    for _ in range(count):
        rank, value = processor.output()
        print(f"{label} {rank}: {value}")


def main() -> None:
    print("=== Code Nexus - Data Processor ===")
    print("Testing Numeric Processor...")
    numeric = NumericProcessor()
    print(f"Trying to validate input '42': {numeric.validate(42)}")
    print(f"Trying to validate input 'Hello': {numeric.validate('Hello')}")
    print("Test invalid ingestion of string 'foo' without prior validation:")
    try:
        numeric.ingest("foo")
    except ValueError as e:
        print(f"Got exception: {e}")
    numbers: list[int | float] = [1, 2, 3, 4, 5]
    print(f"Processing data: {numbers}")
    numeric.ingest(numbers)
    extract(numeric, "Numeric value", 3)

    print("Testing Text Processor...")
    text = TextProcessor()
    print(f"Trying to validate input '42': {text.validate(42)}")
    words = ["Hello", "Nexus", "World"]
    print(f"Processing data: {words}")
    text.ingest(words)
    extract(text, "Text value", 1)

    print("Testing Log Processor...")
    log = LogProcessor()
    print(f"Trying to validate input 'Hello': {log.validate('Hello')}")
    logs = [
        {"log_level": "NOTICE", "log_message": "Connection to server"},
        {"log_level": "ERROR", "log_message": "Unauthorized access!!"},
    ]
    print(f"Processing data: {logs}")
    log.ingest(logs)
    extract(log, "Log entry", 2)


if __name__ == "__main__":
    main()
