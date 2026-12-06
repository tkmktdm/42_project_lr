#!/usr/bin/env python3
# 穴埋め: 終わったら日本語コメントは消す
# 使用可能: next(), range(), len(), print(), import typing,
#           typing.Generator, import random, random.*
import random
import typing

PLAYERS = ["alice", "bob", "charlie", "dylan"]
ACTIONS = ["run", "eat", "sleep", "grab", "move", "climb", "swim",
           "release", "use"]


def gen_event() -> typing.Generator[tuple[str, str], None, None]:
    while True:
        ___A___
    # A: (ランダムな名前, ランダムなアクション) のタプルを1つ渡して一時停止する
    #    ヒント: return ではないキーワード / random.choice


def consume_event(
    events: list[tuple[str, str]]
) -> typing.Generator[tuple[str, str], None, None]:
    while ___B___:
        ___C___
    # B: リストが空になるまで
    # C: ランダムな位置の要素をリストから取り除き、それを yield する
    #    ヒント: random.randrange(len(events)) と list.pop(位置)


def data_stream() -> None:
    print("=== Game Data Stream Processor ===")
    stream = gen_event()
    for i in range(1000):
        name, action = ___D___
        print(f"Event {i}: Player {name} did action {action}")
    # D: ジェネレータから次のイベントを1つ取り出す
    events: list[tuple[str, str]] = []
    for _ in range(10):
        events.append(next(stream))
    print(f"Built list of 10 events: {events}")
    for event in ___E___:
        print(f"Got event from list: {event}")
        print(f"Remains in list: {events}")
    # E: consume_event を for .. in .. で直接使う


if __name__ == "__main__":
    data_stream()
