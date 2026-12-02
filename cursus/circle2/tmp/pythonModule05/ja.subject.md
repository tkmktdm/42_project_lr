# Code Nexus

**デジタルマトリクスにおけるポリモーフィックなデータストリーム**

> **概要:** リアルタイムで適応し進化する高度なデータ処理パイプラインを作りながら、抽象クラス、メソッドのオーバーライド、サブタイプ多態性を身につける。
>
> **バージョン:** 3.1

原文: [en.subject.pdf](en.subject.pdf)。実行例の入出力、クラス名、関数名、ファイル名、指定の文字列は原文のまま記載している。解釈に迷う場合は原文を優先すること。

> **注意:** 同じ「Code Nexus」の名前で、内容を拡張した新版 [pythonModule06_bis](../../pythonModule06_bis/ja.subject.md) がある（Exercise 0〜2 はほぼ同じで、Exercise 3〜4 が追加されている）。

## 目次

- [第 I 章 はじめに](#第-i-章-はじめに)
- [第 II 章 AI に関する指示](#第-ii-章-ai-に関する指示)
- [第 III 章 全般的な指示](#第-iii-章-全般的な指示)
- [第 IV 章 Exercise 0: Data Processor](#第-iv-章-exercise-0-data-processor)
- [第 V 章 Exercise 1: Polymorphic Processing of a Data Stream](#第-v-章-exercise-1-polymorphic-processing-of-a-data-stream)
- [第 VI 章 Exercise 2: Data Pipeline](#第-vi-章-exercise-2-data-pipeline)
- [第 VII 章 提出と評価](#第-vii-章-提出と評価)

---

## 第 I 章 はじめに

**Code Nexus へようこそ、ストリームエンジニア！**

時は 2087 年。広大なデジタル都市ネオ東京では、データが量子ファイバーネットワークを、ネオンに輝く純粋な情報の川のように流れている。Code Nexus は人類の最大の成果としてそびえ立つ。何十億ものデータストリームが集まり、変換され、完全な調和のもとで進化するサイバネティックな大聖堂である。

しかし Nexus はデータを消費するだけではない。データを**理解する**のである。各データストリームは固有のデジタル署名と固有の振る舞いのパターンを持っている。1つのシステムが、これほどの多様性をどうやって理解するのだろうか。

**抽象クラス**、**多態性（ポリモーフィズム）**、**メソッドのオーバーライド**、**継承階層**の原則によって、異なる種類のデータを同じソフトウェアのワークフローで扱えるようになる。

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
- 使用可能な import: `abc` と `typing`。
- すべての標準クラスとコレクション、およびそのメソッドを使用できる（`int`、`str`、`list`、`dict` など）。
- すべての組み込み関数を使用できる。

---

## 第 IV 章 Exercise 0: Data Processor

| 項目 | 内容 |
| --- | --- |
| 課題名 | `data_processor` |
| ディレクトリ | `ex0/` |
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
| ディレクトリ | `ex1/` |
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
| ディレクトリ | `ex2/` |
| 提出ファイル | `data_pipeline.py` |
| 使用可能 | 組み込み関数、標準型、`import typing`、`import abc` |

**エンジニアリング説明:** 最後の課題は、すべてを統合して完全なデータ処理パイプラインを作り、エンタープライズ規模で多態的なアーキテクチャを使いこなしていることを示すことである。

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

---

## 第 VII 章 提出と評価

通常どおり、課題を自分の Git リポジトリに提出すること。ディフェンス（評価）では、リポジトリ内の成果物のみが評価される。ファイル名が正しいか、ためらわず再確認すること。

> 評価では、多態的な振る舞いの説明、メソッドのオーバーライドの実演、新しいデータ型によるシステムの拡張、処理の振る舞いの変更を求められることがある。継承によって、振る舞いを特化させながらコードを再利用できる仕組みを理解しておくこと。

> このプロジェクトの課題で要求されたファイルのみを提出すればよい。
