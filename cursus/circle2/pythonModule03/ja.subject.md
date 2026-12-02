# Data Quest

**Python のコレクションを極める**

> **概要:** データエンジニアとしてデジタルの世界を旅しよう！ ゲームデータを構築、処理しながら、Python の強力なデータ構造を使いこなす。
>
> **バージョン:** 3.1

原文: [en.subject.pdf](en.subject.pdf)。実行例の入出力、クラス名、関数名、ファイル名、指定の文字列は原文のまま記載している。解釈に迷う場合は原文を優先すること。

## 目次

- [第 I 章 まえがき](#第-i-章-まえがき)
- [第 II 章 AI に関する指示](#第-ii-章-ai-に関する指示)
- [第 III 章 はじめに](#第-iii-章-はじめに)
- [第 IV 章 共通の指示](#第-iv-章-共通の指示)
- [第 V 章 Exercise 0: Command Quest](#第-v-章-exercise-0-command-quest)
- [第 VI 章 Exercise 1: Score Cruncher](#第-vi-章-exercise-1-score-cruncher)
- [第 VII 章 Exercise 2: Position Tracker](#第-vii-章-exercise-2-position-tracker)
- [第 VIII 章 Exercise 3: Achievement Hunter](#第-viii-章-exercise-3-achievement-hunter)
- [第 IX 章 Exercise 4: Inventory Master](#第-ix-章-exercise-4-inventory-master)
- [第 X 章 Exercise 5: Stream Wizard](#第-x-章-exercise-5-stream-wizard)
- [第 XI 章 Exercise 6: Data Alchemist](#第-xi-章-exercise-6-data-alchemist)
- [第 XII 章 提出と評価](#第-xii-章-提出と評価)

---

## 第 I 章 まえがき

Twitter の成長初期、スケーリングとは単にサーバーを増やすことではなかった。大規模になった途端に重要になる、小さな判断を直していくことだった。何度も見られたパターンの1つが、リストや配列のような単純な逐次データ構造を使うことだった。手軽で、トラフィックが少ないうちはまったく問題なかったからである。やがてユーザー数が爆発的に増えた。かつては数マイクロ秒で済んでいた「これはすでに存在するか？」という操作が毎秒何百万回も実行されるようになり、静かに性能のボトルネックへと変わっていった。論理的には何も間違っていなかった。コードはきれいで正しかったが、コンテナの選択を誤ったことで、線形時間が本番環境の頭痛の種になったのである。ハッシュベースの構造に置き換えると、たいていは魔法のように問題が解決した。大規模になれば**データ構造こそがアルゴリズムである**ということを、よく思い出させてくれる話である。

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

**おかえり、データエンジニア。デジタルの世界へようこそ！**

Python の基礎を巡る旅で、準備は十分に整った。デジタルガーデンを動かす基本構文を身につけ、現実のシステムをモデル化する堅牢なクラス階層を作り、想定外の事態を例外処理でうまく扱う方法を学んだ。いよいよデータエンジニアリングの核心である**コレクションとデータ構造**に、ゲームの世界を舞台に取り組む準備ができた。

想像してみてほしい。1980 年、パックマンのゲーム状態のすべて、つまりすべてのドット、ゴーストの位置、スコアは、わずか 16KB の RAM に収まっていた。プログラマたちは効率の魔術師でなければならなかった！ 彼らは、データを整理することは単にメモリを節約するためではなく、ゲームの魔法を解き放つためのものだと気づいた。現在に早送りしよう。フォートナイトは 1000 万人を超える同時接続プレイヤーを処理しており、各プレイヤーが毎秒何千ものデータを生み出している。原則は同じで、遊び場が大きくなっただけである！

Python のコレクション型はさまざまな用途向けに設計されており、それぞれに固有の特徴がある。**リスト**（順序あり、インデックスあり、拡張可能）、**タプル**（順序あり、イミュータブル、ハッシュ可能）、**セット**（重複のない要素の順序なしコレクション）、**辞書**（キーと値のペア）である。さらにその上に**ジェネレータ**と**内包表記**があり、強力な構文と振る舞いを加えている。

このクエストでは、ゲーム分析プラットフォームを支える部品を作る。課題ごとに新しいデータ型が解放され、最後にはデータエンジニアのように Python のコレクションを使いこなせるようになる！

> このプロジェクト以降は、課題で正式に導入されたものに限り、新しい Python のデータ構造と、それに関連するすべてのクラスメソッドを使えるようになる。

---

## 第 IV 章 共通の指示

### IV.1 全般的なルール

- プロジェクトは **Python 3.10 以降**で書くこと。
- プロジェクトは **flake8** のコーディング規約に従うこと。
- すべての関数とメソッドに型ヒントを付けること。**mypy** で確認すること。
- 関数は例外をうまく処理し、クラッシュしないようにすること。
- このプロジェクトでは、コマンドライン引数にアクセスする必要がある。これには import の仕組みを通して `sys` モジュールを使う。import については今後のプロジェクトで詳しく扱う。
- **ファイル I/O 操作は禁止**である。すべてのデータはメモリ上で、またはコマンドライン引数を通して処理すること。
- コレクションの使い方のパターンを明確に示すことに集中すること。
- 各データ構造について、基本的な操作と発展的なテクニックの両方を示すこと。

> 次の標準型は、関連するすべてのメソッドとコンストラクタとともに使用できる: `str`、`int`、`float`。

### IV.2 追加のガイドライン

- 成果物は割り当てられた Git リポジトリに提出すること。
- このリポジトリ内の内容のみが評価される。

---

## 第 V 章 Exercise 0: Command Quest

| 項目 | 内容 |
| --- | --- |
| 課題名 | `ft_command_quest` |
| ディレクトリ | `ex0/` |
| 提出ファイル | `ft_command_quest.py` |
| 使用可能 | `import sys`, `sys.argv`, `len()`, `print()` |

ようこそ、データ冒険者！ すべての壮大なクエストは、自分の道具を理解することから始まる。デジタルの世界では、プログラムは外の世界から指示を受け取る必要がある。最初の任務は、プログラムがユーザーからメッセージを受け取る方法を見つけることだ！

いよいよ**リスト**の登場である。自分でリストを作る前に、すでに存在するリストを操作してみよう。`sys` モジュールから使えるコマンドライン引数である。その構造は C と似ていて、文字列の配列である。リストの要素へのアクセスと操作の方法を探ること。

コマンドライン引数として受け取ったデータを表示する簡単なスクリプトを作ること。以下の例をまねること。

```
$> python3 ft_command_quest.py
=== Command Quest ===
Program name: ft_command_quest.py
No arguments provided!
Total arguments: 1
$> python3 ft_command_quest.py hello world 42
=== Command Quest ===
Program name: ft_command_quest.py
Arguments received: 3
Argument 1: hello
Argument 2: world
Argument 3: 42
Total arguments: 4
$> python3 ft_command_quest.py "Data Quest"
=== Command Quest ===
Program name: ft_command_quest.py
Arguments received: 1
Argument 1: Data Quest
Total arguments: 2
```

> `sys.argv` リストにアクセスするには、スクリプトの先頭で `import sys` とするだけでよい。

> 引数と一緒にプログラム名を再び表示しないようにする方法は複数ある。評価で別の解き方について議論できるよう準備しておくこと。

---

## 第 VI 章 Exercise 1: Score Cruncher

| 項目 | 内容 |
| --- | --- |
| 課題名 | `ft_score_analytics` |
| ディレクトリ | `ex1/` |
| 提出ファイル | `ft_score_analytics.py` |
| 使用可能 | `import sys`, `sys.argv`, `len()`, `sum()`, `max()`, `min()`, `print()` |

**任務説明:** コマンドでのやりとりを身につけたところで、データの掃除の時間だ！ プログラムにコマンドを送るユーザーは人間なので、ミスをすることがある。

この課題では、スコアの保存に**リスト**を、不正な入力（ユーザーが数値でない値を渡した場合など）をうまく処理するために `try`/`except` ブロックを使う必要がある。

ゲームのスコアがコマンドライン引数として渡される。次のことを行うこと。

- コマンドライン引数を処理する
- さまざまなエラーのケース（引数なし、数値でない値）を適切なメッセージで処理する
- スコアを保存、整理するための新しいリストを作る
- どんなゲームプレイヤーも喜ぶ基本的な統計（個数、合計、平均、最大、最小、範囲）を計算する
- ゲーム仲間を感心させるくらいかっこいい出力にする（ここでも例をまねてよい）
- コマンドラインで正しい入力と不正な入力の両方が渡された場合は、不正なものを捨て、残った正しい入力で処理を続ける。ただし1つも残らない場合は除く。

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
$> python3 ft_score_analytics.py
=== Player Score Analytics ===
No scores provided. Usage: python3 ft_score_analytics.py <score1> <score2> ...
$> python3 ft_score_analytics.py ab ac
=== Player Score Analytics ===
Invalid parameter: 'ab'
Invalid parameter: 'ac'
No scores provided. Usage: python3 ft_score_analytics.py <score1> <score2> ...
```

---

## 第 VII 章 Exercise 2: Position Tracker

| 項目 | 内容 |
| --- | --- |
| 課題名 | `ft_coordinate_system` |
| ディレクトリ | `ex2/` |
| 提出ファイル | `ft_coordinate_system.py` |
| 使用可能 | `import math`, `math.sqrt()`, `input()`, `round()`, `print()` |

**レベルアップ！** 3D 座標を使いこなす時間だ！ 3D の世界で特定の場所へテレポートするゲームを遊んだことを覚えているだろうか。あるいは、3D 空間の2点間の距離を求める必要があったときのことを。まさにそれを作る！

この課題では、3D 座標 (x, y, z) の保存に**タプル**を使う必要がある。

まず、次のような関数 `get_player_pos()` を書くこと。

- プレイヤーの新しい座標を `x,y,z` の形式でユーザーに尋ねる
- 不適切な入力を処理する
- 正しい座標が入力されるまで再入力を求める
- プレイヤーの現在の 3D 座標を含むタプルを返す

そのうえで、コードは次のことを行う。

- 1組目の座標を取得する
- タプルを表示し、次に各座標を個別に表示する
- 3D の中心 (0, 0, 0) までの距離を計算する（下記参照）
- 新しい座標を取得する
- 2組目と1組目の座標の間の距離を計算する

**距離の公式:** 3D の2点間の距離を求めるには、ユークリッド距離の公式 √((x2 − x1)² + (y2 − y1)² + (z2 − z1)²) を使う。点 (x1, y1, z1) と (x2, y2, z2) の距離は `math.sqrt((x2-x1)**2 + (y2-y1)**2 + (z2-z1)**2)` である。これはピタゴラスの定理を 3D に拡張したものにすぎない！

```
$> python3 ft_coordinate_system.py
=== Game Coordinate System ===
Get a first set of coordinates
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

> `math.sqrt()` を使うには、スクリプトの先頭で `import math` とするだけでよい。

> タプルは石に刻まれたデータのようなものである。一度作られたら変わらない。

---

## 第 VIII 章 Exercise 3: Achievement Hunter

| 項目 | 内容 |
| --- | --- |
| 課題名 | `ft_achievement_tracker` |
| ディレクトリ | `ex3/` |
| 提出ファイル | `ft_achievement_tracker.py` |
| 使用可能 | `len()`, `print()`, `import random`, `random.*`, `set()`, `set.union()`, `set.intersection()`, `set.difference()` |

**実績解除！** 史上最高にかっこいい実績システムを作る時間だ！ レアな実績を解除したときの満足感は知っているだろう。今度はそれをすべて記録するシステムを作るのだ！

この課題では、重複のない実績を保存し、プレイヤー間の実績コレクションを分析する操作（和集合、積集合、差集合）を行うために**セット**を使う必要がある。

実績の大きな固定リストを使って、プレイヤーにランダムなセットを割り当てる関数 `gen_player_achievements()` を作ること。実績の数をランダムに決め、その数だけリストから実績を選んでセットを作り、返す。

そのうえで、コードは次のことを行う。

- 少なくとも4人の異なるプレイヤーの実績セットを生成する
- 全プレイヤーの中で重複のない実績を記録する
- 全プレイヤーが共通して持つ実績を見つける
- プレイヤーごとに、他の誰も持っていない実績を見つける
- プレイヤーごとに、全実績をそろえるのに足りない実績を列挙する

```
$> python3 ft_achievement_tracker.py
=== Achievement Tracker System ===
Player Alice: {'Crafting Genius', 'World Savior', 'Master Explorer', 'Collector Supreme', 'Untouchable', 'Boss Slayer'}
Player Bob: {'Crafting Genius', 'Strategist', 'World Savior', 'Master Explorer', 'Unstoppable', 'Collector Supreme', 'Untouchable'}
Player Charlie: {'Strategist', 'Speed Runner', 'Survivor', 'Master Explorer', 'Treasure Hunter', 'First Steps', 'Collector Supreme', 'Untouchable', 'Sharp Mind'}
Player Dylan: {'Strategist', 'Speed Runner', 'Unstoppable', 'Untouchable', 'Boss Slayer'}
All distinct achievements: {'Crafting Genius', 'Strategist', 'World Savior', 'Speed Runner', 'Survivor', 'Master Explorer', 'Treasure Hunter', 'Unstoppable', 'First Steps', 'Collector Supreme', 'Untouchable', 'Sharp Mind', 'Boss Slayer'}
Common achievements: {'Untouchable'}
Only Alice has: set()
Only Bob has: set()
Only Charlie has: {'Survivor', 'Treasure Hunter', 'First Steps', 'Sharp Mind'}
Only Dylan has: set()
Alice is missing: {'Strategist', 'Speed Runner', 'Survivor', 'Treasure Hunter', 'Unstoppable', 'Hidden Path Finder', 'First Steps', 'Sharp Mind'}
Bob is missing: {'Speed Runner', 'Survivor', 'Treasure Hunter', 'Hidden Path Finder', 'First Steps', 'Sharp Mind', 'Boss Slayer'}
Charlie is missing: {'Crafting Genius', 'World Savior', 'Hidden Path Finder', 'Unstoppable', 'Boss Slayer'}
Dylan is missing: {'Crafting Genius', 'World Savior', 'Survivor', 'Master Explorer', 'Treasure Hunter', 'Hidden Path Finder', 'First Steps', 'Collector Supreme', 'Sharp Mind'}
```

> 要求されたセットがどれも空にならない可能性が高くなるように、実績の総数と各プレイヤーに割り当てる数を調整すること。ところで、Python は空のセットをどう表示するだろうか。それはなぜだろうか。

---

## 第 IX 章 Exercise 4: Inventory Master

| 項目 | 内容 |
| --- | --- |
| 課題名 | `ft_inventory_system` |
| ディレクトリ | `ex4/` |
| 提出ファイル | `ft_inventory_system.py` |
| 使用可能 | `import sys`, `sys.argv`, `len()`, `print()`, `sum()`, `list()`, `round()`, `dict.keys()`, `dict.values()`, `dict.update()` |

**戦利品の時間！** RPG でインベントリを整理したことを覚えているだろうか。伝説の剣を持っているか確認したことは？ 究極のインベントリシステムを作る時間だ！

この課題では、インベントリのデータの保存に**辞書**を使う必要がある。

コードはまず、コマンドライン引数を解析してインベントリシステムを埋める。各引数は `<item_name>:<quantity>` の形式に従わなければならない。不正な引数（構文が不正、重複した引数など）はエラーメッセージを出して捨て、正しいものを辞書に入れる。辞書内の `<quantity>` の値は、後で計算できるように `int` として保存する。

インベントリを操作する時間だ。

- インベントリを表示する
- インベントリに含まれるすべてのアイテムのリストを作って表示する
- インベントリ内の全アイテムの合計数量を計算して表示する
- 各アイテムについて、インベントリ全体に占める数量の割合を表示する
- 最も多いアイテムと最も少ないアイテムを報告する（同数の場合はコマンドラインで先に出てきたものを選ぶ）
- 最後に、新しいアイテムをインベントリに追加し、もう一度表示する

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
Item potion represents 41.7%
Item shield represents 16.7%
Item armor represents 25.0%
Item helmet represents 8.3%
Item most abundant: potion with quantity 5
Item least abundant: sword with quantity 1
Updated inventory: {'sword': 1, 'potion': 5, 'shield': 2, 'armor': 3, 'helmet': 1, 'magic_item': 1}
```

> ゲームの開始時、インベントリはたいてい空である ;)

---

## 第 X 章 Exercise 5: Stream Wizard

| 項目 | 内容 |
| --- | --- |
| 課題名 | `ft_data_stream` |
| ディレクトリ | `ex5/` |
| 提出ファイル | `ft_data_stream.py` |
| 使用可能 | `next()`, `range()`, `len()`, `print()`, `import typing`, `typing.Generator`, `import random`, `random.*` |

**魔法の時間！** ゲームがクラッシュせずに何百万ものイベントをどう処理しているのか、不思議に思ったことはないだろうか。メモリを節約する Python の超能力、**ジェネレータ**の世界へようこそ！

この課題では、`yield` キーワードを使ったジェネレータで、その場でデータストリームを作る必要がある。すべてをメモリに保存するのではなく、必要に応じて値を生成するジェネレータ関数を実装すること。

プレイヤーのリストからランダムな名前を、アクションのリストからランダムなアクションを選ぶ、終わりのないジェネレータ関数 `gen_event()` を作ること。このジェネレータに対して `next()` が呼ばれるたびに、新しいイベントをタプル `(name, action)` として返す。

スクリプトのメイン部分から 1000 回ループし、`gen_event()` から得た 1000 個のイベントをすべて表示すること。

次に、再び `gen_event()` で生成した 10 個のタプルのリストを作ること。

最後に、新しいジェネレータ関数 `consume_event` を作ること。これは先ほど作ったリストを受け取り、その要素を1つランダムに選んでリストから取り除き、yield する。これをリストが空になるまで繰り返す。このジェネレータは `for .. in ..` 構文の中で直接使わなければならない。

```
$> python3 ft_data_stream.py
=== Game Data Stream Processor ===
Event 0: Player bob did action run
Event 1: Player alice did action eat
Event 2: Player bob did action sleep
Event 3: Player bob did action grab
Event 4: Player dylan did action run
Event 5: Player bob did action move
Event 6: Player alice did action move
Event 7: Player dylan did action move
Event 8: Player alice did action climb
Event 9: Player bob did action sleep
Event 10: Player bob did action run
Event 11: Player bob did action swim
Event 12: Player dylan did action swim
Event 13: Player charlie did action sleep
Event 14: Player charlie did action sleep
[...]
Event 992: Player dylan did action eat
Event 993: Player alice did action sleep
Event 994: Player charlie did action move
Event 995: Player charlie did action climb
Event 996: Player bob did action release
Event 997: Player bob did action grab
Event 998: Player bob did action move
Event 999: Player alice did action move
Built list of 10 events: [('charlie', 'move'), ('dylan', 'grab'), ('alice', 'use'), ('alice', 'use'), ('charlie', 'swim'), ('bob', 'run'), ('charlie', 'move'), ('dylan', 'climb'), ('alice', 'use'), ('bob', 'release')]
Got event from list: ('charlie', 'swim')
Remains in list: [('charlie', 'move'), ('dylan', 'grab'), ('alice', 'use'), ('alice', 'use'), ('bob', 'run'), ('charlie', 'move'), ('dylan', 'climb'), ('alice', 'use'), ('bob', 'release')]
Got event from list: ('alice', 'use')
Remains in list: [('charlie', 'move'), ('dylan', 'grab'), ('alice', 'use'), ('bob', 'run'), ('charlie', 'move'), ('dylan', 'climb'), ('alice', 'use'), ('bob', 'release')]
Got event from list: ('charlie', 'move')
Remains in list: [('dylan', 'grab'), ('alice', 'use'), ('bob', 'run'), ('charlie', 'move'), ('dylan', 'climb'), ('alice', 'use'), ('bob', 'release')]
Got event from list: ('charlie', 'move')
Remains in list: [('dylan', 'grab'), ('alice', 'use'), ('bob', 'run'), ('dylan', 'climb'), ('alice', 'use'), ('bob', 'release')]
Got event from list: ('alice', 'use')
Remains in list: [('dylan', 'grab'), ('bob', 'run'), ('dylan', 'climb'), ('alice', 'use'), ('bob', 'release')]
Got event from list: ('bob', 'release')
Remains in list: [('dylan', 'grab'), ('bob', 'run'), ('dylan', 'climb'), ('alice', 'use')]
Got event from list: ('bob', 'run')
Remains in list: [('dylan', 'grab'), ('dylan', 'climb'), ('alice', 'use')]
Got event from list: ('dylan', 'climb')
Remains in list: [('dylan', 'grab'), ('alice', 'use')]
Got event from list: ('alice', 'use')
Remains in list: [('dylan', 'grab')]
Got event from list: ('dylan', 'grab')
Remains in list: []
```

---

## 第 XI 章 Exercise 6: Data Alchemist

| 項目 | 内容 |
| --- | --- |
| 課題名 | `ft_data_alchemist` |
| ディレクトリ | `ex6/` |
| 提出ファイル | `ft_data_alchemist.py` |
| 使用可能 | `import random`, `random.*`, `print()`, `len()`, `sum()`, `round()` |

**ラスボスの時間！** すべてのデータ構造を身につけた。今度はそれらを、エレガントに凝縮された形で見つけよう！ ここであなたは真のデータ錬金術師になる！

この課題では、データを効率よく変換、フィルタするために**リスト内包表記と辞書内包表記**を使う必要がある。これらはデータ処理のための Python の基本機能である。

プレイヤー名のリストを作ること。一部は capitalize されて（先頭が大文字になって）おり、他はそうなっていない。2つのリスト内包表記を作ること。1つ目はすべての名前を capitalize した新しいリストを、2つ目は元のリストから capitalize されている名前だけを集めた新しいリストを作る。

次に、すべて capitalize されたプレイヤー名のリストから辞書を作ろう。名前をキー、決めた範囲内でランダムに生成したスコアを値とする。もちろん、この辞書は内包表記で作る。続いて、平均より高いスコアだけを集めた2つ目の辞書を、これも内包表記で作る。

```
$> python3 ft_data_alchemist.py
=== Game Data Alchemist ===
Initial list of players: ['Alice', 'bob', 'Charlie', 'dylan', 'Emma', 'Gregory', 'john', 'kevin', 'Liam']
New list with all names capitalized: ['Alice', 'Bob', 'Charlie', 'Dylan', 'Emma', 'Gregory', 'John', 'Kevin', 'Liam']
New list of capitalized names only: ['Alice', 'Charlie', 'Emma', 'Gregory', 'Liam']
Score dict: {'Alice': 263, 'Bob': 666, 'Charlie': 907, 'Dylan': 170, 'Emma': 568, 'Gregory': 446, 'John': 90, 'Kevin': 527, 'Liam': 54}
Score average is 410.11
High scores: {'Bob': 666, 'Charlie': 907, 'Emma': 568, 'Gregory': 446, 'Kevin': 527}
```

> 内包表記はセットにも使える。

> 各内包表記は1行で書くこと（行の長さの上限を超える場合を除く）。

---

## 第 XII 章 提出と評価

通常どおり、課題を自分の Git リポジトリに提出すること。ディフェンス（評価）では、リポジトリ内の成果物のみが評価される。ファイル名が正しいか、ためらわず再確認すること。

> 評価では、データ構造の選択理由の説明、コレクション操作の実演、新しい機能による分析システムの拡張を求められることがある。各データ構造の背後にある原則を理解しておくこと。

> このプロジェクトの課題で要求されたファイルのみを提出すればよい。Python のコレクション型とデータ処理の技術を使いこなしていることを明確に示す、きれいで十分に文書化されたコードに集中すること。
