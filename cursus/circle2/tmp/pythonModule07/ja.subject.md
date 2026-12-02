# DataDeck

**抽象的なカードアーキテクチャ**

> **概要:** モジュール化されたカードシステムを作りながら、抽象クラスとインターフェースを使った Python のデザインパターンを身につける。
>
> **バージョン:** 3.0

原文: [en.subject.pdf](en.subject.pdf)。実行例の入出力、クラス名、関数名、ファイル名、指定の文字列は原文のまま記載している。解釈に迷う場合は原文を優先すること。

> **注意:** この課題の内容は、新版 [pythonModule06_bis](../../pythonModule06_bis/ja.subject.md) の Exercise 3〜4 に組み込まれている。

## 目次

- [第 I 章 まえがき](#第-i-章-まえがき)
- [第 II 章 AI に関する指示](#第-ii-章-ai-に関する指示)
- [第 III 章 はじめに](#第-iii-章-はじめに)
- [第 IV 章 全般的な指示](#第-iv-章-全般的な指示)
- [第 V 章 Exercise 0: Creature Factory](#第-v-章-exercise-0-creature-factory)
- [第 VI 章 Exercise 1: Capabilities](#第-vi-章-exercise-1-capabilities)
- [第 VII 章 Exercise 2: Abstract Strategy](#第-vii-章-exercise-2-abstract-strategy)
- [第 VIII 章 提出](#第-viii-章-提出)

---

## 第 I 章 まえがき

全部つかまえよう。でも本当の宝物は、その途中で身につけたスキルだったりする。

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

**DataDeck の世界へようこそ、デッキアーキテクトを目指す者よ！**

想像してみてほしい。あなたは人気のモンスター収集ゲームに着想を得た、クリーチャーのカードゲームを設計している。カードは単なる静的なオブジェクトではない。ファミリー（系統）にまとめることができ、戦略的に使う能力を持った、動的なデータの実体である。しかし課題がある。きれいで保守しやすいコードを保ちながら、何千もの異なるカードの種類を扱える柔軟なシステムをどう作ればよいのだろうか。

その秘密は**抽象的なプログラミングパターン**にある！ 抽象クラスと多態性は前のプロジェクトですでに扱った。今度はより高度なパターン、つまり**抽象ファクトリ**、**追加の能力（ケイパビリティ）**、**ストラテジーパターン**を使う。

この課題では、クリーチャーの世界のカードを操作して、これらの高度なパターンを練習する。最後には、時間とともに進化し改善していけるシステムを設計する、シニアアーキテクトのような考え方ができるようになる。

---

## 第 IV 章 全般的な指示

- プロジェクトは **Python 3.10 以降**で書くこと。
- プロジェクトは **flake8** のコーディング規約に従うこと。
- すべてのコードに網羅的な型アノテーションを付けること。**mypy** で確認すること。
- すべての標準クラスとコレクション、およびそのメソッドを使用できる（`int`、`str`、`list`、`dict` など）。
- `eval()` と `exec()` を除くすべての組み込み関数を使用できる。
- 関数は例外をうまく処理し、クラッシュしないようにすること。
- 外部ライブラリは禁止である。

> **前提条件:** この課題には、Python の継承、抽象クラス、多態性、import を使いこなせることが必要である。関連するプロジェクトを先に終えておくことを勧める。

各課題のフォルダには `__init__.py` ファイルが**必須**である。テスト用のコードはすべて Git リポジトリのルートに置く。

---

## 第 V 章 Exercise 0: Creature Factory

| 項目 | 内容 |
| --- | --- |
| 課題名 | `ex0` |
| ディレクトリ | `ex0/` |
| 提出ファイル | `battle.py`、必要なファイルをすべて含むパッケージとしての `ex0/` |
| 使用可能 | 組み込み関数、標準型、`import typing`、`import abc` |

まずは基本的なクリーチャーカードの作成からゲームを始めよう。ただし、知ってのとおり、クリーチャーはさまざまなファミリーに分類され、進化することができる。この課題では**抽象ファクトリ**というデザインパターンに焦点を当てる。`ex0/` フォルダに次の要素を実装すること。

- クリーチャーの名前と種類（タイプ）の属性を持ち、抽象メソッド `attack` と、クリーチャーの名前と種類を使った標準的なメッセージを返す具象の汎用メソッド `describe` を持つ抽象クラス `Creature`。
- `Creature` を継承する次の具象クラス: `Flameling`、`Pyrodon`、`Aquabub`、`Torragon`。それぞれの `attack` メソッドは適切な文字列メッセージを返す（例を参照）。
- 抽象メソッド `create_base` と `create_evolved` を使って、同じファミリーの基本クリーチャーと進化後クリーチャーを作れる抽象クラス `CreatureFactory`。
- `CreatureFactory` を継承し、各ファミリーの基本クリーチャーと進化後クリーチャーの作成を担当する具象クラス `FlameFactory` と `AquaFactory`（`FlameFactory` は `Flameling` と `Pyrodon`、`AquaFactory` は `Aquabub` と `Torragon`）。
- `ex0` パッケージは具象クリーチャーを直接公開してはならない。公開するのはファクトリだけである。

リポジトリのルートにある `battle.py` スクリプトで `ex0` パッケージをテストする。次のシナリオを実装すること。

- Flameling と Aquabub のファクトリをインスタンス化する。
- ファクトリのオブジェクトを受け取り、基本クリーチャーと進化後クリーチャーを作れること、そして各クリーチャーが `describe` と `attack` を実行できることを確認する、1つの関数を使う。
- 両方のファクトリを受け取り、基本クリーチャー同士を戦わせる別の関数を使う。

> 別のクリーチャーを使ってもよいが、関係する概念（ファミリーと抽象ファクトリ）は守らなければならない。

**実行例:**

```
$> python3 battle.py
Testing factory
Flameling is a Fire type Creature
Flameling uses Ember!
Pyrodon is a Fire/Flying type Creature
Pyrodon uses Flamethrower!
Testing factory
Aquabub is a Water type Creature
Aquabub uses Water Gun!
Torragon is a Water type Creature
Torragon uses Hydro Pump!
Testing battle
Flameling is a Fire type Creature
vs.
Aquabub is a Water type Creature
fight!
Flameling uses Ember!
Aquabub uses Water Gun!
```

---

## 第 VI 章 Exercise 1: Capabilities

| 項目 | 内容 |
| --- | --- |
| 課題名 | `ex1` |
| ディレクトリ | `ex1/` |
| 提出ファイル | `capacitor.py`、必要なファイルをすべて含むパッケージとしての `ex1/` |
| 使用可能 | 組み込み関数、標準型、`import typing`、`import abc` |

次はクリーチャーに能力（ケイパビリティ）を追加しよう！ ただし、いつかこれらの能力がクリーチャー以外にも適用されるかもしれない。そこで能力は分けておきたい。能力の抽象クラスは `Creature` 基底クラスを**継承しない**こと！

`ex1/` フォルダ（パッケージ）に次のものを実装すること。

- 抽象メソッド `heal` を定義する抽象クラス `HealCapability`。このメソッドは、必要なら「target」引数を取ってもよい。
- 抽象メソッド `transform` と `revert` を定義する抽象クラス `TransformCapability`。状態を保持するために属性を使い、その状態はこの能力を持つクリーチャーの `attack` の実装に影響する。
- シンプルにしよう。これらのメソッドは、`attack` メソッドと同じように、動作を説明する簡単な文字列を返す。
- `Creature` と `HealCapability` の両方を継承する次の具象クラス: `Sproutling` と `Bloomelle`。これらは1つのファミリーを形成し、`HealingCreatureFactory`（`CreatureFactory` を継承する）から利用できる。
- `Creature` と `TransformCapability` の両方を継承する次の具象クラス: `Shiftling` と `Morphagon`。これらは1つのファミリーを形成し、`TransformCreatureFactory`（`CreatureFactory` を継承する）から利用できる。
- ここでも、`ex1` パッケージは具象クリーチャーを直接公開してはならない。公開するのはファクトリだけである。

> 当然ながら、`ex0` パッケージの内容を使い、その上にこの課題を作らなければならない。

テストシナリオを定義する時間だ。Git リポジトリのルートにある `capacitor.py` スクリプトは、次のように進める。

- 回復するクリーチャーのファクトリを作る。
- 基本クリーチャー、次に進化後クリーチャーを作り、1) describe、2) attack、3) heal を実行させる。
- 変身するクリーチャーのファクトリを作る。
- 基本クリーチャー、次に進化後クリーチャーを作り、1) describe、2) attack、3) transform、4) もう一度 attack、5) revert を実行させる。

**実行例:**

```
$> python3 capacitor.py
Testing Creature with healing capability
base:
Sproutling is a Grass type Creature
Sproutling uses Vine Whip!
Sproutling heals itself for a small amount
evolved:
Bloomelle is a Grass/Fairy type Creature
Bloomelle uses Petal Dance!
Bloomelle heals itself and others for a large amount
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

---

## 第 VII 章 Exercise 2: Abstract Strategy

| 項目 | 内容 |
| --- | --- |
| 課題名 | `ex2` |
| ディレクトリ | `ex2/` |
| 提出ファイル | `tournament.py`、必要なファイルをすべて含むパッケージとしての `ex2/` |
| 使用可能 | 組み込み関数、標準型、`import typing`、`import abc` |

前の課題で経験したとおり、異なる能力を持つクリーチャーは異なる行動をとる。今回の場合、回復するファミリーは攻撃の後に回復し、変身するファミリーは変身してから攻撃し、元に戻る。さまざまなファミリーから複数のクリーチャーカードを引いてトーナメントで戦わせたくなったとき、各能力を把握した戦闘コードが必要になる。それとも、そうではないのだろうか。

**抽象ストラテジー**パターンを探ってみよう！ そして、いよいよトーナメントの日がやってきた。

`ex2/` フォルダ（パッケージ）に次のものを実装すること。

- 抽象メソッド `act` と `is_valid` を定義する抽象クラス `BattleStrategy`。`is_valid` メソッドはクリーチャーがそのストラテジーに適しているかを示す `bool` を返し、`act` メソッドはトーナメントのスクリプトから呼ばれる。
- `BattleStrategy` を継承する3つの具象クラス:
  - `NormalStrategy`: どのクリーチャーにも適しており、トーナメント中は単に `attack` メソッドを使う。
  - `AggressiveStrategy`: 変身能力を持つクリーチャーに適しており、トーナメント中は変身、攻撃、元に戻る、を行う。
  - `DefensiveStrategy`: 回復能力を持つクリーチャーに適しており、トーナメント中は攻撃してから回復する。
- ストラテジーとクリーチャーの不正な組み合わせがテストされた場合、`is_valid` メソッドは `False` を返す。不正な組み合わせで `act` メソッドが呼ばれた場合は、分かりやすいメッセージ付きの専用の例外を送出する。

いよいよトーナメントを作れる。Git リポジトリのルートにある `tournament.py` スクリプトは、次のように進める。

- さまざまなクリーチャーのファクトリを作る（`ex0` と `ex1` から）。
- 3つのストラテジーを作る。
- 次のような1つの `battle` 関数を定義する:
  - トーナメントの対戦者のリストを受け取る。各対戦者は `CreatureFactory` と `BattleStrategy` からなるタプルとして定義される。
  - 各対戦者を、他のすべての対戦者と1回ずつ戦わせる。
  - 各クリーチャーに対応するストラテジーを使って、各戦闘を進める。
  - クリーチャーとストラテジーの不正なタプルを正しく処理する。

**実行例:**

```
$> python3 tournament.py
Tournament 0 (basic)
[ (Flameling+Normal), (Healing+Defensive) ]
*** Tournament ***
2 opponents involved
* Battle *
Flameling is a Fire type Creature
vs.
Sproutling is a Grass type Creature
now fight!
Flameling uses Ember!
Sproutling uses Vine Whip!
Sproutling heals itself for a small amount
Tournament 1 (error)
[ (Flameling+Aggressive), (Healing+Defensive) ]
*** Tournament ***
2 opponents involved
* Battle *
Flameling is a Fire type Creature
vs.
Sproutling is a Grass type Creature
now fight!
Battle error, aborting tournament: Invalid Creature 'Flameling' for this aggressive strategy
Tournament 2 (multiple)
[ (Aquabub+Normal), (Healing+Defensive), (Transform+Aggressive) ]
*** Tournament ***
3 opponents involved
* Battle *
Aquabub is a Water type Creature
vs.
Sproutling is a Grass type Creature
now fight!
Aquabub uses Water Gun!
Sproutling uses Vine Whip!
Sproutling heals itself for a small amount
* Battle *
Aquabub is a Water type Creature
vs.
Shiftling is a Normal type Creature
now fight!
Aquabub uses Water Gun!
Shiftling shifts into a sharper form!
Shiftling performs a boosted strike!
Shiftling returns to normal.
* Battle *
Sproutling is a Grass type Creature
vs.
Shiftling is a Normal type Creature
now fight!
Sproutling uses Vine Whip!
Sproutling heals itself for a small amount
Shiftling shifts into a sharper form!
Shiftling performs a boosted strike!
Shiftling returns to normal.
```

---

## 第 VIII 章 提出

通常どおり、課題を自分の Git リポジトリに提出すること。ディフェンス（評価）では、リポジトリ内の成果物のみが評価される。ファイル名が正しいか、ためらわず再確認すること。

> 評価では、このプロジェクトで扱ったデザインパターンの説明を求められることがある。実装だけでなく、概念を理解することに集中すること。
