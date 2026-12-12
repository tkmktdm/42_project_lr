# Module 06 bis Code Nexus — 要点だけ版

テーマは**抽象基底クラス（ABC）**・**オーバーライド**・**多態性**と、それを使うパターン（**Protocol によるダックタイピング**、**抽象ファクトリ**、**能力クラス**、**ストラテジー**）。原文は [en.subject.pdf](en.subject.pdf)、全訳は [ja.subject.md](ja.subject.md)。

## 全問共通ルール

- Python 3.10 以上、flake8 が通ること、全コードに型ヒントを付けて mypy で確認すること
- import してよいのは **`abc` と `typing` だけ**（外部ライブラリは禁止）
- `eval()` と `exec()` 以外の組み込み関数は全部使ってよい
- 例外処理で、データストリームが壊れないように守る
- ex0〜ex2 は**ルートに置く1ファイル**で、前の課題を改良していく
- ex3 / ex4 は**パッケージ**（`__init__.py` 必須）。テスト用のスクリプトはルートに置く

```
.
|-- data_processor.py   (ex0)
|-- data_stream.py      (ex1)
|-- data_pipeline.py    (ex2)
|-- ex3/  __init__.py  creature.py  capability.py  creatures.py  factory.py
|-- battle.py  capacitor.py      (ex3 のテスト)
|-- ex4/  __init__.py  strategy.py
`-- tournament.py                (ex4 のテスト)
```

スクリプトは全部、**42_develop（ルート）で実行する**: `cd 42_develop && python3 battle.py`

---

## ex0 `data_processor.py` — 抽象クラスで共通のインターフェースを作る

| クラス | やること |
|---|---|
| `DataProcessor`（ABC） | 抽象メソッド `validate(self, data: Any) -> bool` と `ingest(self, data: Any) -> None`。通常のメソッド `output(self) -> tuple[int, str]` |
| `NumericProcessor` | `int`、`float`、その2つのリスト（混ざっていてもよい）を受け付ける |
| `TextProcessor` | `str` と `str` のリストを受け付ける |
| `LogProcessor` | `dict[str, str]` と、そのリストを受け付ける |

- `validate` は**どの型が来ても**受け取り、取り込めるかを `bool` で返す（シグネチャは親と同じ）
- `ingest` は子クラスで**受け付ける型に合わせたシグネチャ**にする。検証しないで不正なデータが来たら**例外を出す**
- データは**文字列にして、1つずつ分けて**保存する
- `output` は**一番古いデータ**を `(処理した順番, 文字列)` で取り出し、中から消す
- テストで、検証なしに不正なデータを `ingest` に渡す → mypy の警告が出るが**わざと**

```
Testing Numeric Processor...
Trying to validate input '42': True
Trying to validate input 'Hello': False
Test invalid ingestion of string 'foo' without prior validation:
Got exception: Improper numeric data
Processing data: [1, 2, 3, 4, 5]
Extracting 3 values...
Numeric value 0: 1
...
Log entry 0: NOTICE: Connection to server
```

---

## ex1 `data_stream.py` — 多態性でデータを振り分ける

| メソッド | やること |
|---|---|
| `register_processor(proc)` | プロセッサを登録する |
| `process_stream(stream)` | リストの各要素を、受け付けるプロセッサに送る。どれも受け付けなければエラーを表示する |
| `print_processors_stats()` | 各プロセッサの「処理した合計」と「残っている数」を表示する |

- `DataStream` は、プロセッサが**どのクラスかを知らずに** `validate` / `ingest` を呼ぶだけ
- 1つの要素がリストなら、中身の数だけ数える（`[3.14, -1, 2.71]` は3個）

```
Registering Numeric Processor
Send first batch of data on stream: ['Hello world', [3.14, -1, 2.71], [...], 42, ['Hi', 'five']]
DataStream error - Can't process element in stream: Hello world
...
== DataStream statistics ==
Numeric Processor: total 4 items processed, remaining 4 on processor
```

- **考えておくこと:** 多態性のおかげで、DataStream が具体的なクラスを知らずに済むのはなぜか。その利点は何か

---

## ex2 `data_pipeline.py` — Protocol でプラグインを差し替える

- `ExportPlugin`（`typing.Protocol` を継承）: `process_output(self, data: list[tuple[int, str]]) -> None`
- `DataStream.output_pipeline(nb, plugin)`: 各プロセッサから最大 `nb` 個取り出して、プラグインに渡す
- CSV と JSON のプラグインを作る。**`ExportPlugin` を継承しない**（メソッドの形が合っていればよい = ダックタイピング）
- CSV / JSON の文字列は、ライブラリを使わず**自分で組み立てる**

```
Send 3 processed data from each processor to a CSV plugin:
CSV Output:
3.14,-1,2.71
...
Send 5 processed data from each processor to a JSON plugin:
JSON Output:
{"item_3": "42", "item_4": "21", "item_5": "32", "item_6": "42", "item_7": "64"}
```

- **考えておくこと:** ABC と Protocol は、どちらも「クラスが持つべきもの」を決める。実際の違いは何か。なぜプラグインには Protocol が向いているのか

---

## ex3 Entity Factories and Capabilities — 抽象ファクトリと能力

| クラス | 中身 |
|---|---|
| `Creature`（ABC） | 名前と種類。抽象メソッド `attack`、通常のメソッド `describe` |
| `Flameling` / `Pyrodon` | `Creature` だけを継承する |
| `TransformCapability`（ABC） | 抽象メソッド `transform` / `revert`。変身状態を属性で持つ。**`Creature` を継承しない** |
| `Shiftling` / `Morphagon` | `Creature` と `TransformCapability` の**両方**を継承する。変身中は `attack` の結果が変わる |
| `CreatureFactory`（ABC） | 抽象メソッド `create_base` / `create_evolved` |
| `FlameFactory` / `TransformCreatureFactory` | 基本と進化後の実体を作る |

- **`ex3` パッケージが公開するのはファクトリだけ**（具体的な実体は公開しない）
- `battle.py`: ファクトリを受け取って実体を作り、describe と attack をさせる関数と、2つのファクトリの実体を戦わせる関数
- `capacitor.py`: 変身ファクトリの実体に、describe → attack → transform → attack → revert をさせる

```
$> python3 capacitor.py
Testing Creature with transform capability
base:
Shiftling is a Normal type Creature
Shiftling attacks normally.
Shiftling shifts into a sharper form!
Shiftling performs a boosted strike!
Shiftling returns to normal.
```

- **考えておくこと:** `transform` / `revert` を `Creature` に置いていたら、何が壊れて、何ができなくなったか

---

## ex4 Abstract Strategy — 戦い方を差し替える

| クラス | 中身 |
|---|---|
| `BattleStrategy`（ABC） | 抽象メソッド `is_valid`（その実体に使えるか）と `act`（トーナメントから呼ばれる） |
| `NormalStrategy` | どの実体にも使える。`attack` するだけ |
| `AggressiveStrategy` | 変身能力を持つ実体にだけ使える。変身 → 攻撃 → 元に戻る |

- 合わない実体で `act` が呼ばれたら、**自分で作った例外**をメッセージ付きで出す
- 能力は **`isinstance` で確認**する。具体的なファミリー（Flameling かどうか）で判断しては**いけない**
- `tournament.py` の `battle` 関数: `(CreatureFactory, BattleStrategy)` のリストを受け取り、全員と1回ずつ戦わせる。不正な組み合わせなら中止する

```
Tournament 1 (error)
[ (Shiftling+Aggressive), (Flameling+Aggressive) ]
...
Battle error, aborting tournament: Invalid Creature 'Flameling' for this aggressive strategy
```

- **考えておくこと:** トーナメントは実体のファミリーを一度も確認しないのに、戦い方が違うのはなぜか。その判断はどこに移ったか

---

## 評価で聞かれること

- 多態性の説明と、オーバーライドの実演
- 新しいデータ型・新しい実体のファミリー・新しいストラテジーを足して、システムを広げる
- 各パターン（抽象ファクトリ、能力、ストラテジー）が、**なぜ必要なのか**
