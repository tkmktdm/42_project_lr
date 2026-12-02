# Garden Guardian

**スマート農業のためのデータエンジニアリング**

> **概要:** スマートガーデンのための堅牢なデータパイプラインを構築する。センサーの故障に対処し、農業データのストリームを処理し、デジタル温室を元気に保つ頑丈な監視システムを作る方法を学ぶ。
>
> **バージョン:** 3.0

原文: [en.subject.pdf](en.subject.pdf)。実行例の入出力、クラス名、関数名、ファイル名、指定の文字列は原文のまま記載している。解釈に迷う場合は原文を優先すること。

## 目次

- [第 I 章 まえがき](#第-i-章-まえがき)
- [第 II 章 AI に関する指示](#第-ii-章-ai-に関する指示)
- [第 III 章 はじめに](#第-iii-章-はじめに)
- [第 IV 章 全般的な指示](#第-iv-章-全般的な指示)
- [第 V 章 Exercise 0: Agricultural Data Validation](#第-v-章-exercise-0-agricultural-data-validation)
- [第 VI 章 Exercise 1: Agricultural Data Validation Pipeline](#第-vi-章-exercise-1-agricultural-data-validation-pipeline)
- [第 VII 章 Exercise 2: Different Types of Problems](#第-vii-章-exercise-2-different-types-of-problems)
- [第 VIII 章 Exercise 3: Making Your Own Error Types](#第-viii-章-exercise-3-making-your-own-error-types)
- [第 IX 章 Exercise 4: Finally Block - Always Clean Up](#第-ix-章-exercise-4-finally-block---always-clean-up)
- [第 X 章 提出と評価](#第-x-章-提出と評価)

---

## 第 I 章 まえがき

農業データエンジニアリングの世界へようこそ！

Python の基礎（Module 00）とガーデン監視のクラス（Module 01）を土台に、いよいよスマート農業の本当の課題に取り組む準備が整った。現代の農業では、データは灌漑システムを流れる水のように流れている。センサーの値は絶えず流れ込み、気象 API は予報を提供し、IoT デバイスは土壌の pH から温室の湿度まであらゆるものを監視している。

しかし、このデータパイプラインが乱れたらどうなるだろうか。収穫期にセンサーが故障したら？ 重要な監視期間中にネットワーク接続が切れたら？ 壊れたデータが誤った灌漑サイクルを引き起こしそうになったら？

プロの農業データエンジニアは、堅牢なシステムとは失敗を避けるように作られたものではなく、**想定外の事態をうまく処理するように設計されたもの**だと知っている。あなたのデジタル温室は、自然そのものと同じくらいしなやかである必要がある。

Python の**例外処理**の仕組みは、絶対に壊れない農業データパイプラインを作るための道具箱である。センサーの異常を捕捉し、独自の農業アラートを作り、母なる自然（あるいはマーフィーの法則）が襲ってきても**データの整合性を保つ**方法を学ぶ。

このプロジェクトを通して、あなたは基本的なプログラマから農業データエンジニアへと成長し、想定外のことが起きても育ち続ける監視システムを構築する。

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

## 第 III 章 はじめに

**Garden Guardian: スマート農業のためのデータエンジニアリングへようこそ！**

これまでのプロジェクトで作ったガーデン監視の基盤をもとに、農業システム向けの堅牢なデータパイプライン設計という重要なスキルを身につける。

学ぶ内容は次のとおりである。

- 農業データのストリームをリアルタイムで検証し、クリーンにする方法
- IoT センサーネットワークにはどのような種類の障害があるか
- 作物ごとの監視のために独自の農業アラートを作る方法
- データパイプラインの耐障害性と復旧のための基本的な技術
- 分散型の農業システムでデータの整合性を確保する方法

各課題でスマート農業データプラットフォームの部品を1つずつ作り、基本的なセンサー検証から総合的な農業監視システムへと進んでいく。

> **重要:** このプロジェクトは農業データエンジニアリングに焦点を当てている。プログラムでは、現実の農業のシナリオをうまく処理する堅牢なデータパイプラインの作り方を示すこと。

---

## 第 IV 章 全般的な指示

- プログラムは **Python 3.10 以降**で書くこと。
- コードは **flake8** リンタの基準に従うこと。
- すべての関数とメソッドに型ヒントを付けること。コードは **mypy** で確認すること。
- 各課題はそれぞれ独立したファイルに置くこと。
- 基本的なエラー処理の概念を明確に示すことに集中すること。
- 正常時の動作とエラー時のシナリオの両方を示すこと。
- 組み込み例外を適切に使うこと。
- 解答はシンプルにし、学習に集中したものにすること。
- プログラムは**決してクラッシュしてはならない**。

> **データエンジニアリングに関する注意:** このプロジェクトでは、農業システム向けの堅牢なデータパイプライン設計を学ぶ。コードでは、現実の条件下でもデータの整合性を保つ、耐障害性のある監視システムの作り方を示すこと。

> **例外処理:** このモジュールのすべての課題で、エラー処理に `try`/`except` ブロックを使うことが必須である。`try`、`except`、`finally`、`raise` などの Python キーワードは言語の基本機能であり、使用可能な関数に記載する必要はない。
>
> 課題を完成させるために必要な組み込み例外は、どれでも使ってよい。`ValueError`、`TypeError`、`ZeroDivisionError`、`FileNotFoundError`、`KeyError`、`IndexError`、`AttributeError`、基底クラスの `Exception` などが含まれるが、これらに限らない。各課題の説明には、その課題に最も適した例外の種類が書かれている場合がある。

---

## 第 V 章 Exercise 0: Agricultural Data Validation

| 項目 | 内容 |
| --- | --- |
| 課題名 | `ft_first_exception` |
| ディレクトリ | `ex0/` |
| 提出ファイル | `ft_first_exception.py` |
| 使用可能 | `int()`, `print()` |

スマート農業のデータパイプラインは、畑のセンサーから温度の値を受け取る。センサーが壊れたデータを送ってきたり、農家がモバイルアプリから不正な値を入力したりすることがある。データ検証のレイヤーは、不正なデータが農業分析を汚す前に、それを取り除かなければならない。

次のような簡単な関数 `input_temperature(temp_str)` を書くこと。

- 引数として入力文字列を受け取る
- それを数値に変換する
- 温度を整数として返す

次に、`input_temperature()` に対して以下のテストを行う関数 `test_temperature()` を書くこと。

- 正しい入力（`"25"`）を使う
- 不正な入力（`"abc"`）を使う
- `input_temperature()` が失敗した場合を処理し、エラーメッセージを表示する
- エラーが起きてもプログラムが動き続けることを示す

**実行例:**

```
$> python3 ft_first_exception.py
=== Garden Temperature ===
Input data is '25'
Temperature is now 25°C
Input data is 'abc'
Caught input_temperature error: invalid literal for int() with base 10: 'abc'
All tests completed - program didn't crash!
```

> 基底クラスの `Exception` を使ってもよいし、`input_temperature()` がどの例外を送出しうるかを調べてもよい。

> この2つの関数の型ヒントを適切に調整するのはあなたの仕事である。この情報は、すべての課題と今後のプロジェクトにも当てはまるものとする。

---

## 第 VI 章 Exercise 1: Agricultural Data Validation Pipeline

| 項目 | 内容 |
| --- | --- |
| 課題名 | `ft_raise_exception` |
| ディレクトリ | `ex1/` |
| 提出ファイル | `ft_raise_exception.py` |
| 使用可能 | `int()`, `print()` |

実際には、データをさらに細かく管理する必要がある。温度が正しい数値であっても、寒すぎたり暑すぎたりすれば植物は育たない。

Exercise 0 のコードを使い、`input_temperature()` と `test_temperature()` を次のように改良すること。

- `input_temperature` では:
  - 温度が植物にとって妥当な範囲（0〜40℃、境界値を含む）かを確認する
  - 正しければ温度を返し、そうでなければ例外を送出する
- `test_temperature` では:
  - 極端な値（`"100"`、`"-50"`）を使った新しいテストを追加する

ファイルのメイン部分では `test_temperature()` を呼び出すこと。

**実行例:**

```
$> python3 ft_raise_exception.py
=== Garden Temperature Checker ===
Input data is '25'
Temperature is now 25°C
Input data is 'abc'
Caught input_temperature error: invalid literal for int() with base 10: 'abc'
Input data is '100'
Caught input_temperature error: 100°C is too hot for plants (max 40°C)
Input data is '-50'
Caught input_temperature error: -50°C is too cold for plants (min 0°C)
All tests completed - program didn't crash!
```

---

## 第 VII 章 Exercise 2: Different Types of Problems

| 項目 | 内容 |
| --- | --- |
| 課題名 | `ft_different_errors` |
| ディレクトリ | `ex2/` |
| 提出ファイル | `ft_different_errors.py` |
| 使用可能 | `print()`, `open()`, `int()` |

ガーデンのプログラムは、さまざまな種類の問題に出くわす可能性がある。Python には状況ごとに異なる種類のエラーがあり、それらを個別に捕捉することも、まとめて捕捉することもできる。

誤りのあるコードを含む関数 `garden_operations(operation_number)` を書くこと。`operation_number` が 0〜3 の各値のとき、それぞれ異なる誤ったコードが次のいずれかの例外を送出する。

- `ValueError` — 不正なデータが渡されたとき（`int()` に数値ではなく `"abc"` を渡すなど）
- `ZeroDivisionError` — ゼロで割ろうとしたとき
- `FileNotFoundError` — 存在しないファイルを開こうとしたとき（開けていなければ `close()` する必要はない）
- `TypeError` — 混ぜられない異なる型を混ぜようとしたとき（文字列と数値を足してみたことはあるだろうか？）

それ以外の `operation_number` の値では誤ったコードを含まず、単に return する。

次のような `test_error_types()` 関数を作ること。

- それぞれの種類のエラーが起きる様子を示す
- 各エラーを捕捉し、何がおかしかったのかを説明する
- 各エラーの後もプログラムが動き続けることを示す
- 1つの `try:` ブロックで複数のエラーの種類を捕捉する方法を示す

**実行例:**

```
$> python3 ft_different_errors.py
=== Garden Error Types Demo ===
Testing operation 0...
Caught ValueError: invalid literal for int() with base 10: 'abc'
Testing operation 1...
Caught ZeroDivisionError: division by zero
Testing operation 2...
Caught FileNotFoundError: [Errno 2] No such file or directory: '/non/existent/file'
Testing operation 3...
Caught TypeError: can only concatenate str (not "int") to str
Testing operation 4...
Operation completed successfully
All error types tested successfully!
```

> なぜ Python には異なる種類のエラーがあるのだろうか。1つの `try:` だけで複数の種類のエラーを捕捉するにはどうすればよいだろうか。なお、`type()` は使えない。

> `TypeError` を送出する誤ったコードについて、mypy はエラーを表示する。それが mypy の仕事である！ この例外をテストするために、このエラーは意図的に残しておく必要がある。

> `open()` には C ですでに出会っている。Python での使い方はとても簡単である。

---

## 第 VIII 章 Exercise 3: Making Your Own Error Types

| 項目 | 内容 |
| --- | --- |
| 課題名 | `ft_custom_errors` |
| ディレクトリ | `ex3/` |
| 提出ファイル | `ft_custom_errors.py` |
| 使用可能 | `print()` |

Python の組み込みエラーでは、ガーデンのプログラムにとって具体性が足りないことがある。独自のエラーの種類を作ると、コードがより明確で役に立つものになる。

次のシンプルな独自例外クラスを作ること。

- `GardenError` — ガーデンの問題を表す基本的なエラー
- `PlantError` — 植物に関する問題用（`GardenError` を継承する）
- `WaterError` — 水やりに関する問題用（`GardenError` を継承する）

各独自例外は次の条件を満たすこと。

- `Exception`（または `GardenError`）を継承したシンプルなクラスである
- メッセージが渡されなかった場合に、固有のデフォルトのエラーメッセージ（例: "Unknown plant error"）を持つ

次のような関数を作ること。

- さまざまな状況で独自エラーを送出する
- 特定のエラーの種類を捕捉する方法を示す
- `GardenError` を捕捉すれば、ガーデン関連のすべてのエラーを捕捉できることを示す

**実行例:**

```
$> python3 ft_custom_errors.py
=== Custom Garden Errors Demo ===
Testing PlantError...
Caught PlantError: The tomato plant is wilting!
Testing WaterError...
Caught WaterError: Not enough water in the tank!
Testing catching all garden errors...
Caught GardenError: The tomato plant is wilting!
Caught GardenError: Not enough water in the tank!
All custom error types work correctly!
```

> Python の組み込みエラーではなく独自のエラーの種類を作るべきなのはどんなときだろうか。継承は、さまざまな種類のエラーを整理するのにどう役立つだろうか。

---

## 第 IX 章 Exercise 4: Finally Block - Always Clean Up

| 項目 | 内容 |
| --- | --- |
| 課題名 | `ft_finally_block` |
| ディレクトリ | `ex4/` |
| 提出ファイル | `ft_finally_block.py` |
| 使用可能 | `print()`, `str.capitalize()` |

ガーデンのプログラムは、エラーが起きた場合でもリソースを後片付けする必要がある。`finally` ブロックはこれにぴったりである。エラーがあってもなくても必ず実行される。

次のような関数 `water_plant(plant_name)` を書くこと。

- 植物に水をやろうとする
- 植物名が capitalize されていれば（先頭だけ大文字なら）成功する
- 植物名が capitalize されていなければエラーを送出する（前の課題の `PlantError` 例外を使う）
- 成功したらメッセージを表示する

次のような `test_watering_system()` 関数を作ること。

- 水やりシステムを開く（メッセージを表示するだけでよい）
- `water_plant()` を使って複数の植物に水をやる
- `try`/`except`/`finally` の構造を使う
- 植物名が不正で水をやれない場合はエラーを処理する。その場合はテストを中止し、すぐに main に戻る
- `finally` ブロックで必ず水やりシステムを閉じる
- エラーがあっても後片付けが必ず行われることを示す

**実行例:**

```
$> python3 ft_finally_block.py
=== Garden Watering System ===
Testing valid plants...
Opening watering system
Watering Tomato: [OK]
Watering Lettuce: [OK]
Watering Carrots: [OK]
Closing watering system
Testing invalid plants...
Opening watering system
Watering Tomato: [OK]
Caught PlantError: Invalid plant name to water: 'lettuce'
.. ending tests and returning to main
Closing watering system
Cleanup always happens, even with errors!
```

> エラーが起きたときでもリソースを後片付けすることが重要なのはなぜだろうか。`finally` ブロックは、後片付けを必ず行うのにどう役立つだろうか。

---

## 第 X 章 提出と評価

通常どおり、課題を自分の Git リポジトリに提出すること。ディフェンス（評価）では、リポジトリ内の成果物のみが評価される。ファイル名が正しいか、ためらわず再確認すること。

> 評価では、エラー処理の概念の説明、ガーデンのプログラムで例外がどう動くかの実演、システムがさまざまな種類の問題をどう処理するかの提示を求められることがある。自分のコードの背後にある原則を理解しておくこと。

> このプロジェクトの課題で要求されたファイルのみを提出すればよい。エラー処理と防御的プログラミングの概念を明確に示す、きれいで読みやすいコードに集中すること。
