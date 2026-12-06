# Module 03 Data Quest — 要点だけ版

テーマは**コレクション型**（list / tuple / set / dict）と、**ジェネレータ**・**内包表記**。原文は [en.subject.pdf](en.subject.pdf)、全訳は [ja.subject.md](ja.subject.md)。

## 全問共通ルール

- Python 3.10 以上、flake8 が通ること、全関数に型ヒントを付けて mypy で確認すること
- **落ちない**こと（不正な入力は `try` / `except` で処理する）
- **ファイルの読み書きは禁止**（データはメモリ上か、コマンドライン引数で受け取る）
- `str` / `int` / `float` は、メソッドも含めて全問で使ってよい（`split()` `strip()` `capitalize()` など）
- それ以外の組み込み関数は、**その問題の使用可能リストにあるものだけ**。`range()` が使えるのは ex5 だけ、`len()` は ex2 では使えない
- データ構造は、**その課題で導入されてから**使える。list は ex0、tuple は ex2、set は ex3、dict は ex4 から

| ex | 導入されるもの | 使用可能 |
|---|---|---|
| 0 | list（`sys.argv`） | `import sys` `sys.argv` `len()` `print()` |
| 1 | list を自分で作る | `import sys` `sys.argv` `len()` `sum()` `max()` `min()` `print()` |
| 2 | tuple | `import math` `math.sqrt()` `input()` `round()` `print()` |
| 3 | set | `len()` `print()` `import random` `random.*` `set()` `set.union()` `set.intersection()` `set.difference()` |
| 4 | dict | `import sys` `sys.argv` `len()` `print()` `sum()` `list()` `round()` `dict.keys()` `dict.values()` `dict.update()` |
| 5 | ジェネレータ（`yield`） | `next()` `range()` `len()` `print()` `import typing` `typing.Generator` `import random` `random.*` |
| 6 | 内包表記 | `import random` `random.*` `print()` `len()` `sum()` `round()` |

---

## ex0 `ex0/ft_command_quest.py` — コマンドライン引数を表示する

- `sys.argv` は C の `argv` と同じで、`[0]` がプログラム名
- 引数がなければ `No arguments provided!` と表示する
- **評価で聞かれる:** プログラム名を除いて引数だけを表示する方法は複数ある。別の書き方を説明できるようにしておく

```
$> python3 ft_command_quest.py hello world 42
=== Command Quest ===
Program name: ft_command_quest.py
Arguments received: 3
Argument 1: hello
Argument 2: world
Argument 3: 42
Total arguments: 4
```

---

## ex1 `ex1/ft_score_analytics.py` — スコアの統計を出す

- 引数を int に変換して**新しいリスト**に入れる。数字でないものは `Invalid parameter: '..'` と表示して捨て、残りで続ける
- 正しいスコアが1つもなければ Usage を表示して終わる
- 出すもの: 個数、合計、平均、最大、最小、範囲（最大 − 最小）

```
$> python3 ft_score_analytics.py 1500 2300 1800 2100 1950
=== Player Score Analytics ===
Scores processed: [1500, 2300, 1800, 2100, 1950]
Total players: 5
Total score: 9650
Average score: 1930.0
High score: 2300
Low score: 1500
Score range: 800
$> python3 ft_score_analytics.py ab ac
=== Player Score Analytics ===
Invalid parameter: 'ab'
Invalid parameter: 'ac'
No scores provided. Usage: python3 ft_score_analytics.py <score1> <score2> ...
```

---

## ex2 `ex2/ft_coordinate_system.py` — 3D 座標をタプルで扱う

| 作るもの | やること |
|---|---|
| `get_player_pos()` | `x,y,z` を `input()` で入力させる。不正なら理由を表示して**正しく入力されるまで**聞き直す。正しければタプル `(x, y, z)` を返す |

1. 1組目を取得し、タプルと X / Y / Z を個別に表示する
2. 中心 (0, 0, 0) までの距離を出す
3. 2組目を取得し、1組目との距離を出す

- 距離の公式: `math.sqrt((x2-x1)**2 + (y2-y1)**2 + (z2-z1)**2)`。表示は小数第4位まで
- 不正な入力は2種類ある。値が3つでない → `Invalid syntax`、数字にならない → `Error on parameter '..': ...`
- **タプルは一度作ったら変更できない**（座標は変わらない値として扱う）

```
Enter new coordinates as floats in format 'x,y,z': hello world
Invalid syntax
Enter new coordinates as floats in format 'x,y,z': 1.0 , 2.5, 3.0
Got a first tuple: (1.0, 2.5, 3.0)
It includes: X=1.0, Y=2.5, Z=3.0
Distance to center: 4.0311
Get a second set of coordinates
Enter new coordinates as floats in format 'x,y,z': 4,abc,5
Error on parameter 'abc': could not convert string to float: 'abc'
Enter new coordinates as floats in format 'x,y,z': 4,5,6
Distance between the 2 sets of coordinates: 4.9244
```

---

## ex3 `ex3/ft_achievement_tracker.py` — 実績を set で比べる

| 作るもの | やること |
|---|---|
| `gen_player_achievements()` | 実績の固定リストから、ランダムな個数をランダムに選んで set にして返す |

4人以上のプレイヤーについて、次を表示する。

| 表示 | 集合演算 |
|---|---|
| All distinct（誰かが持っている実績） | 和集合 `union` |
| Common（全員が持っている実績） | 積集合 `intersection` |
| Only X has（X だけが持っている実績） | 差集合: X − 他の全員 |
| X is missing（X に足りない実績） | 差集合: 全実績 − X |

- **set は重複を持たず、順番もない**（表示の順番は実行ごとに変わる）
- 実績の総数と1人あたりの数を調整し、どの集合も空になりにくくする
- **評価で聞かれる:** 空の集合はなぜ `{}` ではなく `set()` と表示されるのか

---

## ex4 `ex4/ft_inventory_system.py` — インベントリを dict で管理する

- 引数は `<item_name>:<quantity>` の形。数量は int で保存する
- 不正な引数はエラーを表示して捨てる
  - 形が違う → `Error - invalid parameter '..'`
  - 数量が数字でない → `Quantity error for '..': ...`
  - 2回目以降に出てきたもの → `Redundant item '..' - discarding`
- 出すもの: 辞書、アイテム名のリスト、合計数量、各アイテムの割合（%、小数第1位まで）、最も多い・少ないアイテム（**同数なら先に出たもの**）
- 最後に新しいアイテムを追加して、もう一度表示する

```
$> python3 ft_inventory_system.py sword:1 potion:5 shield:2 armor:3 helmet:1 sword:2 hello key:value
=== Inventory System Analysis ===
Redundant item 'sword' - discarding
Error - invalid parameter 'hello'
Quantity error for 'key': invalid literal for int() with base 10: 'value'
Got inventory: {'sword': 1, 'potion': 5, 'shield': 2, 'armor': 3, 'helmet': 1}
Item list: ['sword', 'potion', 'shield', 'armor', 'helmet']
Total quantity of the 5 items: 12
Item sword represents 8.3%
...
Item most abundant: potion with quantity 5
Item least abundant: sword with quantity 1
Updated inventory: {'sword': 1, 'potion': 5, 'shield': 2, 'armor': 3, 'helmet': 1, 'magic_item': 1}
```

---

## ex5 `ex5/ft_data_stream.py` — ジェネレータでイベントを流す

| 作るもの | やること |
|---|---|
| `gen_event()` | **終わらない**ジェネレータ。`next()` で呼ぶたびに `(ランダムな名前, ランダムなアクション)` を `yield` する |
| `consume_event(list)` | リストからランダムに1つ**取り除いて** `yield` する。リストが空になるまで繰り返す |

1. `gen_event()` から1000個取り出して `Event 0` 〜 `Event 999` を表示する
2. `gen_event()` で10個のタプルのリストを作って表示する
3. `consume_event` を **`for .. in ..` で直接**使い、取り出したイベントと残りのリストを毎回表示する

- **ジェネレータは、値を全部メモリに持たずに、必要になったときに1つずつ作る**

---

## ex6 `ex6/ft_data_alchemist.py` — 内包表記で変換・抽出する

1. 名前のリストを作る（capitalize 済みのものとそうでないものを混ぜる）
2. リスト内包表記を2つ作る。全員を capitalize したリストと、もともと capitalize 済みの名前だけのリスト
3. 辞書内包表記を2つ作る。`{名前: ランダムなスコア}` の辞書と、平均より高いスコアだけの辞書

- **内包表記は1行で書く**（行が長すぎる場合を除く）

```
Initial list of players: ['Alice', 'bob', 'Charlie', 'dylan', 'Emma', 'Gregory', 'john', 'kevin', 'Liam']
New list with all names capitalized: ['Alice', 'Bob', 'Charlie', 'Dylan', 'Emma', 'Gregory', 'John', 'Kevin', 'Liam']
New list of capitalized names only: ['Alice', 'Charlie', 'Emma', 'Gregory', 'Liam']
Score dict: {'Alice': 263, 'Bob': 666, ...}
Score average is 410.11
High scores: {'Bob': 666, 'Charlie': 907, ...}
```

---

## 評価で聞かれること

- そのデータ構造を選んだ理由（list / tuple / set / dict の違い）
- コレクションの操作をその場で実演する
- 新しい機能を足して、分析システムを拡張する
