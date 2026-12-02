# The Codex

**パッケージ、環境、そして錬金術師の道具一式**

> **概要:** 外界から封じられた実験室を用意し、試薬をそろえ、秘密を守り、最後に自分の公式を本物の Python パッケージにまとめる。仮想環境、依存関係の管理、環境変数による設定、そしてパッケージの初期化から循環依存まで、import のあらゆる謎を扱う。
>
> **バージョン:** 1.0

原文: [en.subject.pdf](en.subject.pdf)。実行例の入出力、クラス名、関数名、ファイル名、指定の文字列は原文のまま記載している。解釈に迷う場合は原文を優先すること。

> **bis ルートについて:** この課題は旧 [Module 06（import）](../tmp/pythonModule06/ja.subject.md) と旧 [Module 08（venv・環境変数）](../tmp/pythonModule08/ja.subject.md) をまとめ直したもの。旧版と似ていても細部（スクリプトの数、出力文字列、`ex0/` `ex1/` の配置など）が違うので、必ずこの版を仕様とすること。

## 目次

- [第 I 章 はじめに](#第-i-章-はじめに)
- [第 II 章 AI に関する指示](#第-ii-章-ai-に関する指示)
- [第 III 章 全般的な指示](#第-iii-章-全般的な指示)
- [第 IV 章 Exercise 0: The Sealed Laboratory](#第-iv-章-exercise-0-the-sealed-laboratory)
- [第 V 章 Exercise 1: The Oracle](#第-v-章-exercise-1-the-oracle)
- [第 VI 章 Exercise 2: The Alembic](#第-vi-章-exercise-2-the-alembic)
- [第 VII 章 Exercise 3: Distillation and Transmutation](#第-vii-章-exercise-3-distillation-and-transmutation)
- [第 VIII 章 Exercise 4: Avoid the Explosion](#第-viii-章-exercise-4-avoid-the-explosion)
- [第 IX 章 提出方法](#第-ix-章-提出方法)

---

## 第 I 章 はじめに

**錬金術師の実験室へようこそ、若き見習いよ！**

中世、錬金術師たちは卑金属を金に変えようとした。今日、Python の錬金術師であるあなたは、散らばったコードを整理された再利用可能な魔法の公式へ変える方法を学ぶ。古代の錬金術師が章と節で整理された魔導書（グリモワール）を持っていたように、Python のコードもモジュールとパッケージに整理しなければならない。

しかし、魔導書から始める錬金術師はいない。まずは実験室そのものが必要である。外の世界から封じられた作業場で、実験が失敗してもその壁の外を汚すことはない。次に、外から持ち込む試薬と、誰でも読めるページから秘密を遠ざけておく印章（シジル）が必要になる。

公式を書けるのはその後である。そして、そこから本当の謎が始まる。

- `__init__.py` を使う。単なるフォルダを魔法のパッケージへ変える入り口である
- パッケージが何を公開し、何を隠しておくかを正確に選ぶ
- 遠く離れたモジュールから、遠く離れたモジュールのコードを呼び出す
- 絶対 import と相対 import を使い分ける
- 循環依存を避ける

このコーデックスでは、実験室全体を順番に作り上げる。封じられた作業場、試薬の供給、秘密の印章、そして最後に魔導書そのものである。

> これらの道具をただ動かすのではなく、どう動くのかを理解することに集中すること。真の錬金術師は、変成の過程の一歩一歩を理解しているものである！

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
- すべての標準クラスとコレクション、およびそのメソッドを使用できる（`int`、`str`、`list`、`dict` など）。
- `eval()` と `exec()` を除くすべての組み込み関数を使用できる。
- 各課題はそれぞれ使用可能な import を定めている。それを守ること。それも課題の一部である。
- このプロジェクトのどこであっても、`sys.path` を変更することは禁止である。

> Exercise 0 と 1 では外部ライブラリをインストールして使う。それこそがこの2つで学ぶ内容だからである。Exercise 2〜4 はその反対で、使える import は自分で作るモジュールとファイルだけである。各課題のヘッダを読むこと。

> Exercise 2〜4 では、すべての関数はシンプルにし、文字列を返すようにすること。複雑なロジックではなく、import の概念に集中すること。

このプロジェクトでは、5つの課題を通して1つの実験室を作る。Exercise 0 と 1 はそれぞれのフォルダの中で完結している。Exercise 2、3、4 はリポジトリのルートで1つのパッケージツリーを育てていき、それぞれが前の課題で作ったものに追加していく。プロジェクトの最後には、ツリーは次のようになっているはずである。

```
.
|-- ex0
|   |-- construct.py
|   |-- loading.py
|   |-- pyproject.toml
|   `-- requirements.txt
|-- ex1
|   |-- .env.example
|   |-- .gitignore
|   |-- oracle.py
|   `-- requirements.txt
|-- alchemy
|   |-- __init__.py
|   |-- elements.py
|   |-- potions.py
|   |-- transmutation
|   |   |-- __init__.py
|   |   `-- recipes.py
|   `-- grimoire
|       |-- __init__.py
|       |-- dark_spellbook.py
|       |-- dark_validator.py
|       |-- light_spellbook.py
|       `-- light_validator.py
|-- elements.py
|-- ft_alembic_0.py
|-- ft_alembic_1.py
|-- ft_distillation_0.py
|-- ft_transmutation_0.py
|-- ft_kaboom_0.py
`-- ft_kaboom_1.py
```

---

## 第 IV 章 Exercise 0: The Sealed Laboratory

| 項目 | 内容 |
| --- | --- |
| 課題名 | `ex0` |
| ディレクトリ | `ex0/` |
| 提出ファイル | `construct.py`, `loading.py`, `requirements.txt`, `pyproject.toml` |
| 使用可能 | `os`, `sys`, `site`, `importlib`, `pandas`, `numpy` |

> 「外の世界が届かない部屋でなければ、実験室とは何だろう？」

見習いが何かを混ぜることを許される前に、まず実験室を封じなければならない。失敗した実験が台無しにするのはその実験だけ、という隔離された空間である。Python では、その封じられた部屋が**仮想環境**である。封じてしまえば、見習いはようやく、自分の持ち物すべてを汚すことなく外の世界から試薬を持ち込める。それが**依存関係の管理**である。

この最初の課題では、その準備の両方を扱う。どちらか片方だけでは役に立たないからである。

### Part 1: 部屋を封じる

次のようなプログラム `ex0/construct.py` を作ること。

- 仮想環境の中で実行されているかどうかを検出する
- 現在の Python 環境についての情報を表示する
- 仮想環境が検出されない場合は、仮想環境の作成と有効化の手順を示す
- グローバル環境と仮想環境でのパッケージの保存場所の違いを示す

> プログラムは仮想環境の中でも外でも動作し、それぞれの場合ではっきり異なる出力をしなければならない。

仮想環境の外でテストする:

```
$> python3 ex0/construct.py
# 仮想環境がないことを検出し、手順を表示するはず
```

仮想環境を作ってテストする:

```
$> python3 -m venv lab_env
$> source lab_env/bin/activate
(lab_env) $> python3 ex0/construct.py
# 仮想環境を検出し、詳細を表示するはず
```

> 仮想環境をリポジトリに提出してはならない。必要ならレビュー中に新しく作れるようにしておくこと。

封じられた実験室の外での期待される出力:

```
$> python3 ex0/construct.py
LABORATORY STATUS: You are working in the open
Current Python: /usr/bin/python3.11
Virtual Environment: None detected
WARNING: You are in the global environment!
Every reagent you install here leaks into the whole system.
To seal the laboratory, run:
python3 -m venv lab_env
source lab_env/bin/activate # On Unix
lab_env\Scripts\activate # On Windows
Then run this program again.
```

封じられた実験室の中での出力:

```
$> python3 ex0/construct.py
LABORATORY STATUS: The laboratory is sealed
Current Python: /path/to/lab_env/bin/python
Virtual Environment: lab_env
Environment Path: /path/to/lab_env
SUCCESS: You are working in an isolated environment!
Safe to install reagents without affecting
the global system.
Reagent installation path:
/path/to/lab_env/lib/python3.11/site-packages
```

### Part 2: 試薬をそろえる

> 「試薬がいる。大量の試薬が」

封じられた実験室も、空っぽのままでは役に立たない。さあ試薬を持ち込み、他のどの錬金術師もあなたの実験室を正確に再現できるよう、きちんと宣言しよう。これを、この道の2つの道具 **pip** と **Poetry** で、2回行う。

次のようなプログラム `ex0/loading.py` を作ること。

- いくつかの外部試薬（`pandas` や `numpy` などのライブラリ）を、`ex0/requirements.txt`（pip 用）と `ex0/pyproject.toml`（Poetry 用）の両方で宣言する。
- 宣言した各試薬を import し、インストールされているバージョンを報告する。
- 出力の中で、pip と Poetry の依存関係管理の違いを示す。

> プログラムは、どの試薬が使えるかを検出しなければならない。欠けているものがあれば、pip と Poetry の両方のインストールコマンドを含む役に立つメッセージを表示すること。クラッシュしてはならない。

試薬がインストールされていない状態でテストする:

```
$> python3 ex0/loading.py
# 欠けている依存関係と、pip と Poetry でのインストール手順を表示するはず
```

pip でインストールする:

```
$> pip install -r ex0/requirements.txt
$> python3 ex0/loading.py
# インストールされた試薬のバージョンを一覧表示するはず
```

Poetry でインストールする:

```
$> poetry install
$> poetry run python ex0/loading.py
# Poetry の環境の中で、同じバージョンを一覧表示するはず
```

期待される動作:

```
$> python3 ex0/loading.py
REAGENT STATUS: Loading reagents...
Checking dependencies:
[OK] pandas (2.1.0) - Data manipulation ready
[OK] numpy (1.25.0) - Numerical computation ready
pip vs Poetry:
requirements.txt declares what to install; pip resolves it at install time.
pyproject.toml declares the same constraints, and Poetry pins the resolved
versions in poetry.lock so every install is identical.
All reagents present and accounted for.
```

> 仮想環境は実際には何を隔離し、何を隔離しないのだろうか。そして、単なる `requirements.txt` ではなく Poetry を選ぶのはどんなときだろうか。

---

## 第 V 章 Exercise 1: The Oracle

| 項目 | 内容 |
| --- | --- |
| 課題名 | `ex1` |
| ディレクトリ | `ex1/` |
| 提出ファイル | `oracle.py`, `requirements.txt`, `.env.example`, `.gitignore` |
| 使用可能 | `os`、`sys`、`python-dotenv`、ファイル操作 |

> 「汝自身を知れ」。そしてもっと大事なこと: 自分の魔導書が決して口に出してはならないことを知れ。

オラクルがすべてを知っているのは、実験室全体の設定を読めるからである。現実世界でも、プログラムは機密の知識、つまりデータベースの認証情報、API キー、エンドポイントにアクセスする必要がある。そうした知識を魔導書のページに書き込めば、うっかり `git push` するだけで誰にでも見られてしまう。

あなたの仕事は、**環境変数**と **`.env` ファイル**に基づく設定システムを作り、秘密が公式の中ではなく実験室の隣に置かれるようにすることである。

> `.env` ファイルから環境変数を読み込むには、`python-dotenv` ライブラリを使うこと。目的は、設定に `.env` ファイルがどう使われるかを学ぶことであり、独自のパーサを書くことではない。

### 任務

次のようなプログラム `ex1/oracle.py` を作ること。

- 環境変数から設定を読み込む
- 開発用の設定に `.env` ファイルを使う
- 開発用の設定と本番用の設定で異なる振る舞いをする
- 設定が欠けている場合を適切に処理し、クラッシュしない

> 開発環境と本番環境の違いをどう示すかは自由に選んでよい。ただし、プログラムをテストしたときに出力で違いが見えなければならない。

### 設定

プログラムは次の設定変数を扱うこと。

- `MATRIX_MODE` — "development" または "production"
- `DATABASE_URL` — データ保存先の接続文字列
- `API_KEY` — 外部サービス用の秘密鍵
- `LOG_LEVEL` — ログの詳細度
- `ZION_ENDPOINT` — リモートネットワークの URL

> 本物の秘密情報を決してバージョン管理にコミットしないこと！ `.env` ファイルは `ex1/.gitignore` に記載されていなければならず、その理由を説明できなければならない。

設定なしでテストする:

```
$> python3 ex1/oracle.py
# デフォルト値を表示し、設定が欠けていることを警告するはず
```

`.env` ファイルを使う:

```
$> cp ex1/.env.example ex1/.env
$> # ex1/.env を自分の値で編集する
$> python3 ex1/oracle.py
# .env ファイルから設定を読み込むはず
```

環境変数で上書きする:

```
$> MATRIX_MODE=production API_KEY=secret123 python3 ex1/oracle.py
# .env ファイルより環境変数を優先するはず
```

期待される出力の例:

```
$> python3 ex1/oracle.py
ORACLE STATUS: Consulting the configuration...
Configuration loaded:
Mode: development
Database: Connected to local instance
API Access: Authenticated
Log Level: DEBUG
Remote Network: Online
Configuration security check:
[OK] No hardcoded secrets detected
[OK] .env file properly ignored by git
[OK] Production overrides available
The Oracle sees all configurations.
```

> 秘密情報の置き場所として、ソースコード内の定数より環境変数のほうがよいのはなぜだろうか。それでもまだ安全でない点は何だろうか。

---

## 第 VI 章 Exercise 2: The Alembic

| 項目 | 内容 |
| --- | --- |
| 課題名 | `alembic` |
| 提出ファイル | `elements.py`, `alchemy/__init__.py`, `alchemy/elements.py`, `ft_alembic_0.py`, `ft_alembic_1.py` |
| 使用可能 | 組み込み関数、標準型、このプロジェクトで自分が作るモジュールのみ |

実験室は封じられ、試薬がそろい、設定も済んだ。公式を書く時間だ。

どんな錬金術師も、蒸留器（アランビック）に入れるシンプルな材料から始める。ただし、手元にある材料もあれば、戸棚の奥にしまわれている材料もある。この課題では、それぞれに手を届かせる import の仕組みと、パッケージが外の世界に何を見せるかを決める入り口について学ぶ。

まず、実験室のアーキテクチャの部品を作る。

`elements.py`（リポジトリのルート）には次のものを含める。

- 文字列 "Fire element created" を返すだけの関数 `create_fire()`。
- 文字列 "Water element created" を返すだけの関数 `create_water()`。

`alchemy/elements.py` には次のものを含める。

- 文字列 "Earth element created" を返すだけの関数 `create_earth()`。
- 文字列 "Air element created" を返すだけの関数 `create_air()`。

`alchemy/__init__.py` には次のものを含める。

- `alchemy` パッケージのインターフェースから `create_air` を公開するために必要なもの。`create_earth` を公開するものは何も含めない。`ft_alembic_1.py` を参照。

次に、2つのスクリプトでこのアーキテクチャをテストする。それぞれ異なる方法で元素にアクセスする。

- `ft_alembic_0.py` は `import ...` の構文でルートの `elements.py` にアクセスし、fire を作る。
- `ft_alembic_1.py` は `import alchemy` でパッケージのインターフェースを通り、air を作る。次に、同じインターフェースを通して `create_earth()` を呼ぼうとする。`alchemy/elements.py` にはまさにその関数が定義されているにもかかわらず、これは失敗しなければならない。例外を捕捉してもしなくてもよい。これは学習目的のためだけである。ここでは mypy のエラーが出るが、意図的である。

> `__init__.py` ファイルで flake8 や mypy のエラーに出会うかもしれない。その場合は一般的な慣習に従うこと。

**実行例:**

```
$> python3 ft_alembic_0.py
=== Alembic 0 ===
Using: 'import ...' structure to access elements.py
Testing create_fire: Fire element created
$> python3 ft_alembic_1.py
=== Alembic 1 ===
Accessing the alchemy module using 'import alchemy'
Testing create_air: Air element created
Now show that not all functions can be reached
This will raise an exception!
Testing the hidden create_earth: Traceback (most recent call last):
  File "/tmp/Python/module-05-bis/ft_alembic_1.py", line 12, in <module>
    print(f"{alchemy.create_earth()}")
             ^^^^^^^^^^^^^^^^^^^^
AttributeError: module 'alchemy' has no attribute 'create_earth'. Did you mean: 'create_air'?
```

> `alchemy/elements.py` は `create_earth` を定義しているのに、`ft_alembic_1.py` は `import alchemy` を通してそれに届かない。何も隠していないし、何も private にしていない。では、`__init__.py` はいったい何を変えたのだろうか。

---

## 第 VII 章 Exercise 3: Distillation and Transmutation

| 項目 | 内容 |
| --- | --- |
| 課題名 | `transmutation` |
| 提出ファイル | `alchemy/potions.py`、パッケージとしての `alchemy/transmutation/`、`ft_distillation_0.py`、`ft_transmutation_0.py` |
| 使用可能 | 組み込み関数、標準型、このプロジェクトで自分が作るモジュールのみ |

入れ子の import の技を身につけよう。モジュールをまたぎ、サブパッケージの奥まで、遠く離れたファイルから遠く離れたコードを呼び出す。

### Distillation（蒸留）

実験室のアーキテクチャを新しい部品で改良する。

`alchemy/potions.py` には次のものを含める。

- 文字列 "Healing potion brewed with '[作った earth 元素]' and '[作った air 元素]'" を返す関数 `healing_potion()`。
- 文字列 "Strength potion brewed with '[作った fire 元素]' and '[作った water 元素]'" を返す関数 `strength_potion()`。
- 4つの基本元素に届くために必要なその他のもの。そのうち2つはパッケージの外にあることに注意すること。

1つのスクリプトでこれらの新しい公式を確認する。

- `ft_distillation_0.py` は `from ... import ...` の構文で `alchemy/potions.py` に直接アクセスし、healing と strength の両方のポーションを調合する。

**実行例:**

```
$> python3 ft_distillation_0.py
=== Distillation 0 ===
Direct access to alchemy/potions.py
Testing strength_potion: Strength potion brewed with 'Fire element created' and 'Water element created'
Testing healing_potion: Healing potion brewed with 'Earth element created' and 'Air element created'
```

### The Great Transmutation（大いなる変成）

さらに一段深く、サブパッケージへ進み、絶対 import と相対 import をめぐる古代からの論争に決着をつけよう。

`alchemy/transmutation/recipes.py` には次のものを含める。

- 文字列 "Recipe transmuting Lead to Gold: brew '[作った air]' and '[作った strength ポーション]' mixed with '[作った fire]'" を返す関数 `lead_to_gold()`。
- 少なくとも1つの絶対 import と1つの相対 import。

そのレシピに届く1つのスクリプトを作ること。

- `ft_transmutation_0.py` は `import ...` の構文で `alchemy/transmutation/recipes.py` に直接アクセスし、鉛を金に変える。

**実行例:**

```
$> python3 ft_transmutation_0.py
=== Transmutation 0 ===
Using file alchemy/transmutation/recipes.py directly
Testing lead to gold: Recipe transmuting Lead to Gold: brew 'Air element created' and 'Strength potion brewed with 'Fire element created' and 'Water element created'' mixed with 'Fire element created'
```

> 錬金術師は、どんなときに絶対的な経路を使い、どんなときに相対的な経路を使うべきだろうか。

---

## 第 VIII 章 Exercise 4: Avoid the Explosion

| 項目 | 内容 |
| --- | --- |
| 課題名 | `grimoire` |
| 提出ファイル | パッケージとしての `alchemy/grimoire/`、`ft_kaboom_0.py`、`ft_kaboom_1.py` |
| 使用可能 | 組み込み関数、標準型、このプロジェクトで自分が作るモジュールのみ |

最後の謎であり、実験室を破壊する謎。それが**循環依存**である。2つのモジュールが終わりのないループで互いを呼び出そうとすると起きる。

同じ機能を2回書く。1回目は動くように、2回目は爆発するように。ポイントは、両者の違いが構文1行の違いではなく、**1つの設計上の判断**の違いだということである。

### 光の魔導書（生き残る）

`alchemy/grimoire/light_spellbook.py` には次のものを含める。

- 光の魔法で使える材料のリストを返す関数 `light_spell_allowed_ingredients()`: "earth"、"air"、"fire"、"water"。
- 呪文が記録されたか却下されたかを述べる文字列を返す関数 `light_spell_record(spell_name: str, ingredients: str)`。その判定は下のバリデータによる。

`alchemy/grimoire/light_validator.py` には次のものを含める。

- 材料と "VALID" または "INVALID" のキーワードを含む文字列を返す関数 `validate_ingredients(ingredients: str)`。呪文書が許可する材料を少なくとも1つ含んでいれば（大文字小文字は区別しない）、材料は有効である。

問題の形に注目すること。呪文書は判定のためにバリデータを必要とし、バリデータは何が許可されているかを知るために呪文書を必要とする。どちらのファイルも相手を必要としている。これを爆発させない方法はいくつかある。1つを選び、評価で他の方法も説明できるよう準備しておくこと。

### 闇の魔導書（生き残らない）

次に、闇版として `dark_spellbook.py` と `dark_validator.py` を書くこと。関数名には `dark_` の接頭辞を付け、闇の材料は "bats"、"frogs"、"arsenic"、"eyeball" とする。

今回は、相互依存を素朴なやり方で、両方のファイルの先頭に書き、壊れたままにしておくこと。このペアは失敗のデモなので、本当に失敗しなければならない。

> 光のファイルをコピーして関数名を変えるだけにしてはならない。import の循環こそが自分の選んで変えた点になるよう、闇のペアは意図して書くこと。その対比こそがこの課題のすべてである。

最後に、いくつか呪文を試す。

- `ft_kaboom_0.py` は `grimoire` パッケージにアクセスし、光の呪文を問題なく記録する。
- `ft_kaboom_1.py` は `dark_spellbook.py` に直接アクセスし、闇の呪文を記録しようとする。これは失敗して例外を送出し、実験室が爆発したことを示さなければならない。捕捉してもしなくてもよい。学習目的のためだけである。

**実行例:**

```
$> python3 ft_kaboom_0.py
=== Kaboom 0 ===
Using grimoire module directly
Testing record light spell: Spell recorded: Fantasy (Earth, wind and fire - VALID)
$> python3 ft_kaboom_1.py
=== Kaboom 1 ===
Access to alchemy/grimoire/dark_spellbook.py directly
Test import now - THIS WILL RAISE AN UNCAUGHT EXCEPTION
Traceback (most recent call last):
  File "/tmp/Python/module-05-bis/ft_kaboom_1.py", line 7, in <module>
    from alchemy.grimoire.dark_spellbook import dark_spell_record
  File "/tmp/Python/module-05-bis/alchemy/grimoire/dark_spellbook.py", line 2, in <module>
    from .dark_validator import validate_ingredients
  File "/tmp/Python/module-05-bis/alchemy/grimoire/dark_validator.py", line 2, in <module>
    from .dark_spellbook import dark_spell_allowed_ingredients
ImportError: cannot import name 'dark_spell_allowed_ingredients' from partially initialized module 'alchemy.grimoire.dark_spellbook' (most likely due to a circular import) (/tmp/Python/module-05-bis/alchemy/grimoire/dark_spellbook.py)
```

> どちらの魔導書も、互いを必要とする2つのファイルを描いている。なぜ片方だけが爆発するのだろうか。

---

## 第 IX 章 提出方法

通常どおり、課題を自分の Git リポジトリに提出すること。ディフェンス（評価）では、リポジトリ内の成果物のみが評価される。

期待されるファイルツリーを Git リポジトリのルートに置くこと。**仮想環境や `.env` ファイルは提出しないこと。**

> 評価では、新しい実験室を一から封じること、任意の import の仕組みを説明すること、パッケージが公開するものを変えること、循環依存を壊して直すことを求められることがある。謎を、実装だけでなく理解しておくこと。
