# Code Nexus

**抽象アーキテクチャ: データストリームからバトル戦略まで**

> **概要:** 抽象基底クラス、メソッドのオーバーライド、サブタイプ多態性を身につけ、それをシニアアーキテクトが実際に使うパターン、つまり構造的部分型（structural typing）、抽象ファクトリ、交換可能なストラテジーで活用する。
>
> **バージョン:** 1.0

原文: [en.subject.pdf](en.subject.pdf)。実行例の入出力、クラス名、関数名、ファイル名、指定の文字列は原文のまま記載している。解釈に迷う場合は原文を優先すること。

> **bis ルートについて:** Exercise 0〜2 は旧 [Module 05](../tmp/pythonModule05/ja.subject.md) とほぼ同じ（違いはファイルをリポジトリのルートに直接置くことと、Exercise 2 の最後の問い）。Exercise 3〜4 は旧 [Module 07](../tmp/pythonModule07/ja.subject.md) を作り直したもので、Aqua 系・Healing 系・DefensiveStrategy がなくなり、ディレクトリ名も `ex3/` `ex4/` に変わっている。必ずこの版を仕様とすること。

## 目次

- [第 I 章 はじめに](#第-i-章-はじめに)
- [第 II 章 AI に関する指示](#第-ii-章-ai-に関する指示)
- [第 III 章 全般的な指示](#第-iii-章-全般的な指示)
- [第 IV 章 Exercise 0: Data Processor](#第-iv-章-exercise-0-data-processor)
- [第 V 章 Exercise 1: Polymorphic Processing of a Data Stream](#第-v-章-exercise-1-polymorphic-processing-of-a-data-stream)
- [第 VI 章 Exercise 2: Data Pipeline](#第-vi-章-exercise-2-data-pipeline)
- [第 VII 章 Exercise 3: Entity Factories and Capabilities](#第-vii-章-exercise-3-entity-factories-and-capabilities)
- [第 VIII 章 Exercise 4: Abstract Strategy](#第-viii-章-exercise-4-abstract-strategy)
- [第 IX 章 提出と評価](#第-ix-章-提出と評価)

---

## 第 I 章 はじめに

**Code Nexus へようこそ、ストリームエンジニア！**

時は 2087 年。広大なデジタル都市ネオ東京では、データが量子ファイバーネットワークを、ネオンに輝く純粋な情報の川のように流れている。Code Nexus は人類の最大の成果としてそびえ立つ。何十億ものデータストリームが集まり、変換され、完全な調和のもとで進化するサイバネティックな大聖堂である。

しかし Nexus はデータを消費するだけではない。データを**理解する**のである。各データストリームは固有のデジタル署名と固有の振る舞いのパターンを持っている。1つのシステムが、これほどの多様性をどうやって理解するのだろうか。

**抽象クラス**、**多態性（ポリモーフィズム）**、**メソッドのオーバーライド**、**継承階層**の原則によって、異なる種類のデータを同じソフトウェアのワークフローで扱えるようになる。

その理解を2つの段階で築いていく。まずは土台である。抽象的なプロセッサの階層、どんなものでも処理できる相手へ振り分けるストリーム、そして正しく振る舞いさえすればどんなエクスポーターでも受け入れるプラグインシステムを作る。

次はアーキテクチャである。Nexus の奥深くでは戦闘サンドボックスが動いており、人工の実体（エンティティ）同士を戦わせるシミュレーションでエンジンの負荷試験をしている。これらの実体も単なる別のクラス階層にすぎないが、土台だけでは答えられない問いを教えてくれる。誰がオブジェクトを作ってよいのか。系統樹を壊さずに、ある型に追加の能力をどう取り付けるのか。呼び出し側のコードに気づかれることなく、実行時にアルゴリズムをどう差し替えるのか。

未来へようこそ。Code Nexus へようこそ。

---

## 第 II 章 AI に関する指示

### 背景

学習の過程で、AI はさまざまな作業の助けになる。AI ツールの多様な能力と、それが自分の作業をどう支えられるかを時間をかけて探ること。ただし、常に慎重に扱い、結果を批判的に評価すること。コード、ドキュメント、アイデア、技術的な説明のいずれであっても、自分の質問が適切だったか、生成された内容が正確かを完全に確信することはできない。仲間は、ミスや見落としを避けるための貴重な存在である。

### 主なメッセージ

- AI を使って、繰り返しの作業や面倒な作業を減らす。
- 将来のキャリアに役立つプロンプト技術を、コーディング、非コーディングの両面で伸ばす。
- AI の仕組みを学び、よくあるリスク、偏り、倫理的な問題を予測して避けられるようにする。
- 仲間と協力しながら、技術力とパワースキルの両方を伸ばし続ける。
- **自分が完全に理解し、責任を持てる AI 生成物だけを使う。**

### 学習者のルール

- 時間をかけて AI ツールを試し、その仕組みを理解すること。そうすることで倫理的に使い、偏りを減らせる。
- プロンプトを書く前に問題について考えること。そうすることで、正確な用語を使った、より明確で詳しく適切なプロンプトを書ける。
- AI が生成したものはすべて、体系的に確認、見直し、疑問視、テストする習慣をつけること。
- 必ず仲間のレビューを受けること。自分だけの検証に頼らないこと。

### このフェーズの成果

- 汎用的なプロンプト技術と、特定分野に特化したプロンプト技術を伸ばす。
- AI ツールを効果的に使って生産性を高める。
- 計算論的思考、問題解決力、適応力、協働力を引き続き強化する。

### コメントと例

- 試験や評価など、本当の理解を示さなければならない場面に繰り返し出会う。技術力と対人スキルの両方を伸ばして備えること。
- 自分の考えを説明し、仲間と議論すると、理解の穴が見えてくることが多い。仲間との学びを優先すること。
- AI ツールはあなた固有の文脈を知らず、一般的な回答をしがちである。同じ環境にいる仲間は、より適切で正確な気づきを与えてくれる。
- AI は最もありそうな答えを生成しがちだが、仲間は別の視点や価値あるニュアンスを提供できる。品質の確認役として仲間を頼ること。

**✓ 良い例**

AI に「ソート関数はどうテストすればいい？」と聞く。いくつかのアイデアをもらい、試して、結果を仲間とレビューする。一緒にやり方を改善する。

**✗ 悪い例**

AI に関数を丸ごと書かせ、プロジェクトにコピペする。ピア評価でそれが何をしていて、なぜそうなのかを説明できない。信頼を失い、プロジェクトも落とす。

**✓ 良い例**

AI にパーサの設計を手伝ってもらう。そのロジックを仲間と一緒に順に追う。バグを2つ見つけ、一緒に書き直して、より良く、きれいで、完全に理解したものにする。

**✗ 悪い例**

プロジェクトの重要な部分を Copilot に生成させる。コンパイルは通るが、パイプの処理を説明できない。評価で根拠を示せず、プロジェクトを落とす。

---

## 第 III 章 全般的な指示

- プロジェクトは **Python 3.10 以降**で書くこと。
- プロジェクトは **flake8** のコーディング規約に従うこと。
- すべてのコードに網羅的な型アノテーションを付けること。**mypy** で確認すること。
- 例外処理によって、データストリームが壊れないように守ること。
- 使用可能な import: `abc` と `typing`。外部ライブラリは禁止である。
- すべての標準クラスとコレクション、およびそのメソッドを使用できる（`int`、`str`、`list`、`dict` など）。
- `eval()` と `exec()` を除くすべての組み込み関数を使用できる。

> **前提条件:** Exercise 3 と 4 はパッケージとして作られ、互いを import する。`__init__.py` や、パッケージが何を公開するかの選び方に慣れていない場合は、先にパッケージングのプロジェクトを終えておくこと。

Exercise 0〜2 はリポジトリのルートに置く単一のファイルで、それぞれが前の課題を改良したものである。Exercise 3 と 4 はパッケージであり、それぞれに `__init__.py` ファイルが**必須**である。テスト用のスクリプトはすべてリポジトリのルートに置く。

プロジェクトの最後には、ツリーは次のようになっているはずである。

```
.
|-- data_processor.py
|-- data_stream.py
|-- data_pipeline.py
|-- ex3
|   |-- __init__.py
|   `-- (課題に必要なすべてのファイル)
|-- battle.py
|-- capacitor.py
|-- ex4
|   |-- __init__.py
|   `-- (課題に必要なすべてのファイル)
`-- tournament.py
```

---

## 第 IV 章 Exercise 0: Data Processor

| 項目 | 内容 |
| --- | --- |
| 課題名 | `data_processor` |
| 提出ファイル | `data_processor.py` |
| 使用可能 | 組み込み関数、標準型、`import typing`、`import abc` |

**エンジニアリング説明:** Code Nexus へようこそ！ データ処理システムの土台を作ろう。基本となるプロセッサのアーキテクチャを作り、異なるデータ型がそれぞれ固有の特徴を保ちながら、共通の処理インターフェースを共有できることを示す。

この課題では、ABC（Abstract Base Class、抽象基底クラス）を使った**抽象クラス**を使う必要がある。まずは共通のインターフェースを持つ別々のクラスを作る。次の課題で、それらを同じワークフローに統合する。

次のアーキテクチャを構築すること。

- `ABC` を継承し、共通の処理インターフェースを定義する抽象クラス `DataProcessor`。
- `DataProcessor` クラスを継承し、それぞれ異なる種類のデータを処理する3つの特化クラス `NumericProcessor`、`TextProcessor`、`LogProcessor`。
- `DataProcessor` の2つの抽象メソッド: 入力データが現在のデータプロセッサに適しているかを確認する `validate` と、入力データを処理する `ingest`。各特化クラスはこれらのメソッドをオーバーライドする必要がある。
- `DataProcessor` の1つの通常メソッド: 取り込んだデータを出力する `output`。

次の制約を守ること。

- `validate` メソッドは、`DataProcessor` クラスで `validate(self, data: Any) -> bool` として定義する。特化クラスでオーバーライドするメソッドも同じシグネチャにする。どんなデータが送られてくるか分からないので、あらゆる型を受け付けなければならないからである。このメソッドは、渡されたデータをこのデータプロセッサが取り込めるかどうかを示す `bool` を返す。
- `ingest` メソッドは、`DataProcessor` クラスで `ingest(self, data: Any) -> None` として定義する。特化クラスでオーバーライドするメソッドは、受け付ける型に合わせた独自のシグネチャを持つ。ユーザーが `ingest` を呼ぶ前にデータを検証せず、不正なデータを渡した場合は、例外を送出しなければならない。
- `output` メソッドは、`DataProcessor` クラスで `output(self) -> tuple[int, str]` として定義する。特化クラスでオーバーライドする必要はない。
- `NumericProcessor` は `int`、`float`、およびその両方の型のリスト（型が混在したリストを含む）を取り込む。データを文字列に変換して内部に保存し（各要素は分けたまま）、`output` メソッドで1つずつ取り出されるのを待つ。オーバーライドする `ingest` メソッドのシグネチャは、受け付ける型を反映しなければならない。
- `TextProcessor` は `str` と文字列のリストを取り込む。データを内部に保存し（各要素は分けたまま）、`output` メソッドで1つずつ取り出されるのを待つ。オーバーライドする `ingest` メソッドのシグネチャは、受け付ける型を反映しなければならない。
- `LogProcessor` は文字列のキーと値のペアからなる `dict`、およびその型のリストを取り込む。データを文字列に変換して内部に保存し（各要素は分けたまま）、`output` メソッドで1つずつ取り出されるのを待つ。オーバーライドする `ingest` メソッドのシグネチャは、受け付ける型を反映しなければならない。
- `output` メソッドは、データプロセッサの内部に保存されている最も古いデータを、データプロセッサ内での対応する処理順位とともに取り出す。取り出したデータはデータプロセッサから削除される。

最後に、アーキテクチャをテストすること。

- 各特化クラスのインスタンスを作る。
- 各クラスについて、`validate` メソッドで正しいデータと不正なデータをテストする。
- 事前の検証なしに、少なくとも1つの不正なデータを `ingest` メソッドに渡し、例外が送出されることを確認する。これにより mypy の警告が出るが、意図的なものである。
- 各データプロセッサにさまざまなデータを取り込ませ、`output` で取り出す。

**実行例:**

```
$> python3 data_processor.py
=== Code Nexus - Data Processor ===
Testing Numeric Processor...
Trying to validate input '42': True
Trying to validate input 'Hello': False
Test invalid ingestion of string 'foo' without prior validation:
Got exception: Improper numeric data
Processing data: [1, 2, 3, 4, 5]
Extracting 3 values...
Numeric value 0: 1
Numeric value 1: 2
Numeric value 2: 3
Testing Text Processor...
Trying to validate input '42': False
Processing data: ['Hello', 'Nexus', 'World']
Extracting 1 value...
Text value 0: Hello
Testing Log Processor...
Trying to validate input 'Hello': False
Processing data: [{'log_level': 'NOTICE', 'log_message': 'Connection to server'}, {'log_level': 'ERROR', 'log_message': 'Unauthorized access!!'}]
Extracting 2 values...
Log entry 0: NOTICE: Connection to server
Log entry 1: ERROR: Unauthorized access!!
```

---

## 第 V 章 Exercise 1: Polymorphic Processing of a Data Stream

| 項目 | 内容 |
| --- | --- |
| 課題名 | `data_stream` |
| 提出ファイル | `data_stream.py` |
| 使用可能 | 組み込み関数、標準型、`import typing`、`import abc` |

**エンジニアリング説明:** 複数のデータ型を同時に扱える、適応型のストリーム処理ワークフローを作る時間だ。

Exercise 0 のコードを使い、次のように改良すること。

- 異なる型を含むデータのストリームを受け取り、多態的な振る舞いを使って各要素を適切なデータプロセッサへ振り分ける `DataStream` クラスを作る。
- このクラスは、データストリームを処理する新しいデータプロセッサを登録できる
  `def register_processor(self, proc: DataProcessor) -> None:`
  メソッドを実装する。
- このクラスは、引数として受け取ったリストの各要素を分析し、登録済みの適切なデータプロセッサへ送る
  `def process_stream(self, stream: list[typing.Any]) -> None:`
  メソッドを実装する。どのデータプロセッサも要素を処理できない場合はエラーメッセージを表示する。
- 最後に、このクラスはストリームの統計を表示する `def print_processors_stats(self) -> None:` メソッドを実装する。
- データストリームが正しく処理されることを示すテストシナリオを作る。登録済みデータプロセッサの統計を表示し、各データプロセッサの `output` メソッドで要素を消費し、更新された統計を表示する。

**実行例:**

```
$> python3 data_stream.py
=== Code Nexus - Data Stream ===
Initialize Data Stream...
== DataStream statistics ==
No processor found, no data
Registering Numeric Processor
Send first batch of data on stream: ['Hello world', [3.14, -1, 2.71], [{'log_level': 'WARNING', 'log_message': 'Telnet access! Use ssh instead'}, {'log_level': 'INFO', 'log_message': 'User wil is connected'}], 42, ['Hi', 'five']]
DataStream error - Can't process element in stream: Hello world
DataStream error - Can't process element in stream: [{'log_level': 'WARNING', 'log_message': 'Telnet access! Use ssh instead'}, {'log_level': 'INFO', 'log_message': 'User wil is connected'}]
DataStream error - Can't process element in stream: ['Hi', 'five']
== DataStream statistics ==
Numeric Processor: total 4 items processed, remaining 4 on processor
Registering other data processors
Send the same batch again
== DataStream statistics ==
Numeric Processor: total 8 items processed, remaining 8 on processor
Text Processor: total 3 items processed, remaining 3 on processor
Log Processor: total 2 items processed, remaining 2 on processor
Consume some elements from the data processors: Numeric 3, Text 2, Log 1
== DataStream statistics ==
Numeric Processor: total 8 items processed, remaining 5 on processor
Text Processor: total 3 items processed, remaining 1 on processor
Log Processor: total 2 items processed, remaining 1 on processor
```

> 多態性によって、`DataStream` は具体的な実装を知らないまま、ストリーム内の異なるデータ型をどう扱えるのだろうか。この設計アプローチの利点は何だろうか。

---

## 第 VI 章 Exercise 2: Data Pipeline

| 項目 | 内容 |
| --- | --- |
| 課題名 | `data_pipeline` |
| 提出ファイル | `data_pipeline.py` |
| 使用可能 | 組み込み関数、標準型、`import typing`、`import abc` |

**エンジニアリング説明:** 土台づくりの最後の課題は、すべてを統合して完全なデータ処理パイプラインを作り、エンタープライズ規模で多態的なアーキテクチャを使いこなしていることを示すことである。

Exercise 1 のコードを使い、完全なデータパイプラインになるよう改良すること。`DataStream` クラスはすでに入力ストリームを正しく処理している。今度はパイプラインの出力部分を扱う必要がある。これは、**ダックタイピング**によってエクスポート互換にしたエクスポートクラスのプラグインシステムを使って実現する。

次のものを実装すること。

- 特別なクラス `Protocol` を継承した新しいクラス `ExportPlugin`。
- このクラスは次のメソッドを定義する。これは各エクスポートプラグインに対する制約として機能する:
  `def process_output(self, data: list[tuple[int, str]]) -> None:`
  引数 `data` の型はタプルのリストであり、`DataProcessor` クラスの `output` メソッドの戻り値に対応する。
- `DataStream` クラスは新たに
  `def output_pipeline(self, nb: int, plugin: ExportPlugin) -> None:`
  メソッドを実装する。これは `process_stream` を呼んだ後に使うもので、登録済みのすべてのデータプロセッサから `nb` 個の要素を消費し、渡された互換プラグインを使ってエクスポートする。
- 少なくとも CSV エクスポートプラグインと JSON エクスポートプラグインを作る。これらのプラグインのために特別な import を使う必要はない。正しい CSV と JSON の文字列を手作業で作ること。

**実行例:**

```
$> python3 data_pipeline.py
=== Code Nexus - Data Pipeline ===
Initialize Data Stream...
== DataStream statistics ==
No processor found, no data
Registering Processors
Send first batch of data on stream: ['Hello world', [3.14, -1, 2.71], [{'log_level': 'WARNING', 'log_message': 'Telnet access! Use ssh instead'}, {'log_level': 'INFO', 'log_message': 'User wil is connected'}], 42, ['Hi', 'five']]
== DataStream statistics ==
Numeric Processor: total 4 items processed, remaining 4 on processor
Text Processor: total 3 items processed, remaining 3 on processor
Log Processor: total 2 items processed, remaining 2 on processor
Send 3 processed data from each processor to a CSV plugin:
CSV Output:
3.14,-1,2.71
CSV Output:
Hello world,Hi,five
CSV Output:
WARNING: Telnet access! Use ssh instead,INFO: User wil is connected
== DataStream statistics ==
Numeric Processor: total 4 items processed, remaining 1 on processor
Text Processor: total 3 items processed, remaining 0 on processor
Log Processor: total 2 items processed, remaining 0 on processor
Send another batch of data: [21, ['I love AI', 'LLMs are wonderful', 'Stay healthy'], [{'log_level': 'ERROR', 'log_message': '500 server crash'}, {'log_level': 'NOTICE', 'log_message': 'Certificate expires in 10 days'}], [32, 42, 64, 84, 128, 168], 'World hello']
== DataStream statistics ==
Numeric Processor: total 11 items processed, remaining 8 on processor
Text Processor: total 7 items processed, remaining 4 on processor
Log Processor: total 4 items processed, remaining 2 on processor
Send 5 processed data from each processor to a JSON plugin:
JSON Output:
{"item_3": "42", "item_4": "21", "item_5": "32", "item_6": "42", "item_7": "64"}
JSON Output:
{"item_3": "I love AI", "item_4": "LLMs are wonderful", "item_5": "Stay healthy", "item_6": "World hello"}
JSON Output:
{"item_2": "ERROR: 500 server crash", "item_3": "NOTICE: Certificate expires in 10 days"}
== DataStream statistics ==
Numeric Processor: total 11 items processed, remaining 3 on processor
Text Processor: total 7 items processed, remaining 0 on processor
Log Processor: total 4 items processed, remaining 0 on processor
```

> `DataProcessor` は ABC で、`ExportPlugin` は Protocol である。どちらも、クラスが何を提供しなければならないかを制約する。実際の違いは何だろうか。そして、なぜプラグインシステムには後者が向いているのだろうか。

---

## 第 VII 章 Exercise 3: Entity Factories and Capabilities

| 項目 | 内容 |
| --- | --- |
| 課題名 | `ex3` |
| 提出ファイル | `battle.py`、`capacitor.py`、必要なファイルをすべて含むパッケージとしての `ex3/` |
| 使用可能 | 組み込み関数、標準型、`import typing`、`import abc` |

**エンジニアリング説明:** データの層から Nexus の戦闘サンドボックスへ移る。そこでは人工の実体同士を戦わせるシミュレーションで、エンジンの負荷試験をしている。

抽象的な階層の書き方はもう知っている。Exercise 0 で作ったからである。この課題は、その階層が残した2つの問いに答える。1つ目は、**誰がオブジェクトを作るのか**。実体はファミリー（系統）単位で存在し、進化する。呼び出し側のコードは、自分がどの具象クラスを受け取るのかを知らなくてよいはずである（抽象ファクトリパターン）。2つ目は、**ある型に能力を与えるとき、その能力が世界中のすべての実体のものであるかのように装わずに済ませるにはどうするか**（独立した抽象クラスとして保たれる能力）。

`ex3/` パッケージに次のものを実装すること。

- 実体の名前と種類（タイプ）の属性を持ち、抽象メソッド `attack` と、名前と種類から標準的なメッセージを作って返す具象メソッド `describe` を持つ抽象クラス `Creature`（`ABC` を継承する）。
- `Creature` を継承する2つの単純な具象実体: `Flameling` と `Pyrodon`（それぞれの `attack` は適切なメッセージを返す。例を参照）。
- 抽象メソッド `transform` と `revert` を定義する抽象クラス `TransformCapability`（`ABC` を継承する）。これは `Creature` を**継承してはならない**。能力をすべての実体に押しつけるべきではないからである。属性で変身状態を保持し、その状態によって `attack` の戻り値が変わる。
- `Creature` と `TransformCapability` の両方を継承する2つの具象実体: `Shiftling` と `Morphagon`。
- 抽象メソッド `create_base` と `create_evolved` を持つ抽象クラス `CreatureFactory`（`ABC` を継承する）。
- `CreatureFactory` を継承する2つの具象ファクトリ: `FlameFactory`（基本は `Flameling`、進化後は `Pyrodon`）と `TransformCreatureFactory`（基本は `Shiftling`、進化後は `Morphagon`）。
- `ex3` パッケージが公開するのはファクトリだけでなければならない。具象実体を公開してはならない。

> デザインパターン（抽象ファクトリと、`Creature` を継承しない能力）を正しく実装している限り、実体とファクトリに別の名前を使ってもよい。

`battle.py`（リポジトリのルート）はファクトリのインターフェースをテストする。

- 両方のファクトリをインスタンス化する。
- ファクトリを受け取り、基本の実体、次に進化後の実体を作り、それぞれに describe と attack をさせる1つの関数。
- 2つのファクトリを受け取り、それぞれの基本の実体同士を戦わせる別の関数。

**実行例:**

```
$> python3 battle.py
Testing factory
Flameling is a Fire type Creature
Flameling uses Ember!
Pyrodon is a Fire/Flying type Creature
Pyrodon uses Flamethrower!
Testing factory
Shiftling is a Normal type Creature
Shiftling attacks normally.
Morphagon is a Normal/Dragon type Creature
Morphagon attacks normally.
Testing battle
Flameling is a Fire type Creature
vs.
Shiftling is a Normal type Creature
fight!
Flameling uses Ember!
Shiftling attacks normally.
```

`capacitor.py`（ルート）は変身能力を試す。

- 変身ファクトリを作り、その基本の実体と進化後の実体を作る。
- それぞれについて: describe、attack、transform、もう一度 attack、revert。

**実行例:**

```
$> python3 capacitor.py
Testing Creature with transform capability
base:
Shiftling is a Normal type Creature
Shiftling attacks normally.
Shiftling shifts into a sharper form!
Shiftling performs a boosted strike!
Shiftling returns to normal.
evolved:
Morphagon is a Normal/Dragon type Creature
Morphagon attacks normally.
Morphagon morphs into a dragonic battle form!
Morphagon unleashes a devastating morph strike!
Morphagon stabilizes its form.
```

> 能力は、あえて `Creature` ではないものとして作った抽象クラスである。もし `transform` と `revert` を `Creature` 基底クラスに置いていたら、何が壊れ、何が不可能になっていただろうか。

---

## 第 VIII 章 Exercise 4: Abstract Strategy

| 項目 | 内容 |
| --- | --- |
| 課題名 | `ex4` |
| 提出ファイル | `tournament.py`、必要なファイルをすべて含むパッケージとしての `ex4/` |
| 使用可能 | 組み込み関数、標準型、`import typing`、`import abc` |

前の課題で見たとおり、能力を持つ実体は異なる行動をとる。変身する実体は変身、攻撃、元に戻る、を行い、単純な実体はただ攻撃する。さまざまなファミリーから実体を引いてトーナメントで戦わせたくなったとき、各能力を把握した戦闘コードが必要になるだろう。それとも、そうではないのだろうか。**抽象ストラテジー**パターンを使おう。

`ex4/` パッケージに次のものを実装すること。

- 抽象メソッド `act` と `is_valid` を定義する抽象クラス `BattleStrategy`（`ABC` を継承する）。`is_valid` は実体がそのストラテジーに適しているかを示す `bool` を返し、`act` はトーナメントから呼ばれる。
- `BattleStrategy` を継承する2つの具象ストラテジー:
  - `NormalStrategy`: どの実体にも適しており、単に `attack` を呼ぶ。
  - `AggressiveStrategy`: 変身能力を持つ実体に適しており、変身、攻撃、元に戻る、を行う。
- ストラテジーが適していない実体で `act` が呼ばれた場合は、分かりやすいメッセージ付きの専用の例外を送出する。

> ストラテジーは能力を `isinstance` で確認し、具象のファミリーで判断しては決してならない。単純なストラテジーと能力を意識したストラテジーがそれぞれ1つ以上ある限り、ストラテジーを追加してもよい。

続いて、`tournament.py` スクリプト（ルート）は次のことを行う。

- `ex3` の実体ファクトリとストラテジーを作る。
- 対戦者のリスト（それぞれが `CreatureFactory` と `BattleStrategy` のタプル）を受け取り、各対戦者を他のすべての対戦者と1回ずつ対戦させ、各実体のストラテジーを適用し、実体とストラテジーの組み合わせが不正なら中止する、1つの `battle` 関数を定義する。

**実行例:**

```
$> python3 tournament.py
Tournament 0 (basic)
[ (Flameling+Normal), (Shiftling+Aggressive) ]
*** Tournament ***
2 opponents involved
* Battle *
Flameling is a Fire type Creature
vs.
Shiftling is a Normal type Creature
now fight!
Flameling uses Ember!
Shiftling shifts into a sharper form!
Shiftling performs a boosted strike!
Shiftling returns to normal.
Tournament 1 (error)
[ (Shiftling+Aggressive), (Flameling+Aggressive) ]
*** Tournament ***
2 opponents involved
* Battle *
Shiftling is a Normal type Creature
vs.
Flameling is a Fire type Creature
now fight!
Shiftling shifts into a sharper form!
Shiftling performs a boosted strike!
Shiftling returns to normal.
Battle error, aborting tournament: Invalid Creature 'Flameling' for this aggressive strategy
```

> トーナメントのコードは実体がどのファミリーに属するかを一度も確認しないのに、それぞれが異なる戦い方をする。その判断はどこへ移ったのだろうか。そして、新しい能力が追加される日に、それは何をもたらしてくれるだろうか。

---

## 第 IX 章 提出と評価

通常どおり、課題を自分の Git リポジトリに提出すること。ディフェンス（評価）では、リポジトリ内の成果物のみが評価される。ファイル名が正しいか、ためらわず再確認すること。

> 評価では、多態的な振る舞いの説明、メソッドのオーバーライドの実演、新しいデータ型・新しい実体のファミリー・新しいストラテジーによるシステムの拡張、処理の振る舞いの変更を求められることがある。継承によって、振る舞いを特化させながらコードを再利用できる仕組みと、各デザインパターン（抽象ファクトリ、能力、抽象ストラテジー）がそもそもなぜ存在するのかを理解しておくこと。

> このプロジェクトの課題で要求されたファイルのみを提出すればよい。
