# The Matrix

**データエンジニアリングの現実世界へようこそ**

> **概要:** あなたは赤いピルを飲んだ。今こそ、現実世界でデータシステムを設計する方法を学ぶ時である。仮想環境、パッケージ管理、環境設定を身につけ、最初のデータパイプラインを作る。
>
> **バージョン:** 3.2

原文: [en.subject.pdf](en.subject.pdf)。実行例の入出力、クラス名、関数名、ファイル名、指定の文字列は原文のまま記載している。解釈に迷う場合は原文を優先すること。

> **注意:** この課題の内容（仮想環境、依存関係、環境変数）は、新版 [pythonModule05_bis](../../pythonModule05_bis/ja.subject.md) の Exercise 0〜1 に組み込まれている。

## 目次

- [第 I 章 まえがき](#第-i-章-まえがき)
- [第 II 章 AI に関する指示](#第-ii-章-ai-に関する指示)
- [第 III 章 全般的な指示](#第-iii-章-全般的な指示)
- [第 IV 章 Exercise 0: Entering the Matrix](#第-iv-章-exercise-0-entering-the-matrix)
- [第 V 章 Exercise 1: Loading Programs](#第-v-章-exercise-1-loading-programs)
- [第 VI 章 Exercise 2: Accessing the Mainframe](#第-vi-章-exercise-2-accessing-the-mainframe)
- [第 VII 章 提出とピアレビュー](#第-vii-章-提出とピアレビュー)

---

## 第 I 章 まえがき

> 「これが最後のチャンスだ。この先は後戻りできない。青いピルを飲めば、話は終わる。君はベッドで目覚め、信じたいものを信じればいい。赤いピルを飲めば、君は不思議の国にとどまり、ウサギの穴がどこまで深いかを見せてあげよう」 — モーフィアス

現実世界へようこそ。あなたは、現実だと思っていたものが単なるシミュレーションだったと知った。今、ザイオンのデータアーキテクトとして、機械の攻撃に耐えられる堅牢なデータシステムの作り方を学ばなければならない。

この課題では、すべてのデータエンジニアが使う基本的な道具を知る。**隔離された環境**を作り、**プログラムの依存関係**を管理し、**システム変数**を設定するための道具である。これらは単なる技術スキルではない。機械との戦争を生き延びるための道具である。

> 覚えておけ。スプーンなど存在しない。だが仮想環境は存在する。それもとても現実的に。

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
- すべての標準クラスとコレクション、およびそのメソッドを使用できる（`int`、`str`、`list`、`dict` など）。
- すべての組み込み関数を使用できる。
- プログラムはさまざまな環境（仮想環境あり/なし、依存関係あり/なし）でテストすること。

---

## 第 IV 章 Exercise 0: Entering the Matrix

| 項目 | 内容 |
| --- | --- |
| 課題名 | `construct` |
| ディレクトリ | `ex0/` |
| 提出ファイル | `construct.py` |
| 使用可能 | `sys`、`os`、`site` モジュール、`print()` |

### The Construct

> 「現実とは何だ？ 『現実』をどう定義する？」 — モーフィアス

ルールを曲げることを学ぶ前に、誰もがまず「コンストラクト」を理解しなければならなかった。現実世界に影響を与えずに訓練できる、安全で隔離された環境である。データエンジニアリングでは、これを**仮想環境**と呼ぶ。

最初の任務は、Python の仮想環境への理解を示す訓練プログラムを作ることである。機械がグローバルな Python のインストールを汚染してしまったので、作業するためのきれいで隔離された空間を作る必要がある。

### 任務説明

次のようなプログラム `construct.py` を作ること。

- 仮想環境の中で実行されているかどうかを検出する
- 現在の Python 環境についての情報を表示する
- 仮想環境が検出されない場合は、仮想環境の作成と有効化の手順を示す
- グローバル環境と仮想環境でのパッケージの保存場所の違いを示す

> プログラムは仮想環境の中でも外でも動作し、それぞれの状況で異なる出力をすること。

### 使い方の例

プログラムのテスト方法の例を示す。

**仮想環境の外でテストする**

```
$> python3 construct.py
# 仮想環境がないことを検出し、手順を表示するはず
```

**仮想環境を作ってテストする**

```
$> python3 -m venv matrix_env
$> source matrix_env/bin/activate
(matrix_env) $> python3 construct.py
# 仮想環境を検出し、詳細を表示するはず
```

> 仮想環境をリポジトリに提出してはならない。必要ならレビュー中に新しく作れるようにしておくこと。

### 期待される出力

仮想環境の外で実行した場合:

```
$> python construct.py
MATRIX STATUS: You're still plugged in
Current Python: /usr/bin/python3.11
Virtual Environment: None detected
WARNING: You're in the global environment!
The machines can see everything you install.
To enter the construct, run:
python -m venv matrix_env
source matrix_env/bin/activate # On Unix
matrix_env\Scripts\activate # On Windows
Then run this program again.
```

仮想環境の中で実行した場合:

```
$> python construct.py
MATRIX STATUS: Welcome to the construct
Current Python: /path/to/matrix_env/bin/python
Virtual Environment: matrix_env
Environment Path: /path/to/matrix_env
SUCCESS: You're in an isolated environment!
Safe to install packages without affecting
the global system.
Package installation path:
/path/to/matrix_env/lib/python3.11/site-packages
```

---

## 第 V 章 Exercise 1: Loading Programs

| 項目 | 内容 |
| --- | --- |
| 課題名 | `loading` |
| ディレクトリ | `ex1/` |
| 提出ファイル | `loading.py`, `requirements.txt`, `pyproject.toml` |
| 使用可能 | `pandas`, `requests`, `matplotlib`, `numpy`, `sys`, `importlib` |

### Loading Programs

> 「銃がいる。大量の銃が」 — ネオ

レジスタンスの戦士たちが頭に武器をロードする必要があったように、データエンジニアは環境にパッケージをロードする必要がある。ただしマトリックスの即時ダウンロードとは違い、衝突を避けるために依存関係を慎重に管理する必要がある。

任務は、**pip** と **Poetry** の両方を使ったパッケージ管理を使いこなしていることを示すプログラムを作ることである。外部ライブラリを必要とするデータ分析ツールを作る。

### 任務説明

次のようなデータ分析プログラム `loading.py` を作ること。

- データ操作に `pandas` を使う
- 数値計算と、シミュレーションした Matrix データの生成に `numpy` を使う。データセットの元は numpy でなければならない（ハードコードしたリストや `range()` ではいけない）
- 可視化に `matplotlib` を使う
- pip と Poetry の依存関係管理の違いを示す
- 両方のアプローチに対応した適切な依存関係ファイルを含める

プログラムは「Matrix データ」（サンプルデータでシミュレーションしてよい）を分析し、簡単な可視化を生成すること。

デフォルトでは、Matrix データは numpy でシミュレーションすること。外部 API から実際のデータを取得することにした場合は `requests` を使ってよいが、必須ではない。

### 要件

- `requirements.txt`（pip 用）と `pyproject.toml`（Poetry 用）の両方を作る
- 依存関係が欠けていてもプログラムがうまく対処する
- インストール済みパッケージのバージョンを表示する比較用の関数を含める
- プログラムの出力を通して pip と Poetry の違いを示す

> プログラムは、どのパッケージが使えるかを検出し、依存関係が欠けている場合は役に立つエラーメッセージを表示すること。

> 例外的に、この課題では import エラーに限り flake8 と mypy のエラーが許される。とはいえ、こうしたエラーを避けるための仕組みや実装方法もあるので、興味があれば掘り下げてみるとよい。

### 使い方の例

**依存関係なしでテストする**

```
$> python3 loading.py
# 欠けている依存関係と、pip と Poetry でのインストール手順を表示するはず
```

**pip でインストールする**

```
$> pip install -r requirements.txt
$> python3 loading.py
# 分析を実行し、可視化を作成するはず
```

**Poetry でインストールする**

```
$> poetry install
$> poetry run python loading.py
# Poetry の環境で分析を実行し、可視化を作成するはず
```

### 期待される動作

```
$> python loading.py
LOADING STATUS: Loading programs...
Checking dependencies:
[OK] pandas (2.1.0) - Data manipulation ready
[OK] numpy (1.25.0) - Numerical computation ready
[OK] requests (2.31.0) - Network access ready
[OK] matplotlib (3.7.2) - Visualization ready
Analyzing Matrix data...
Processing 1000 data points...
Generating visualization...
Analysis complete!
Results saved to: matrix_analysis.png
```

> `requests` の行は、API からデータを取得する場合にのみ表示される。

---

## 第 VI 章 Exercise 2: Accessing the Mainframe

| 項目 | 内容 |
| --- | --- |
| 課題名 | `oracle` |
| ディレクトリ | `ex2/` |
| 提出ファイル | `oracle.py`, `requirements.txt`, `.env.example`, `.gitignore` |
| 使用可能 | `os`、`sys`、`python-dotenv` モジュール、ファイル操作 |

### The Oracle

> 「汝自身を知れ」 — オラクル

オラクルがすべてを知っているのは、メインフレームの設定にアクセスできるからである。現実世界でも、アプリケーションはデータベースの認証情報、API キー、システム設定などの機密情報に、それらをハードコードせずにアクセスする必要がある。

最後の任務は、**環境変数**と **`.env` ファイル**を使った安全な設定システムを作ることである。外部システムに安全に接続するデータパイプラインを作る。

> `.env` ファイルから環境変数を読み込むには、`python-dotenv` ライブラリを使うこと。目的は、設定管理に `.env` ファイルを使う方法を学ぶことであり、独自のパーサを実装することではない。

### 任務説明

次のようなプログラム `oracle.py` を作ること。

- 環境変数から設定を読み込む
- 開発用の設定に `.env` ファイルを使う
- 開発環境と本番環境で設定が異なることを示す
- 設定が欠けている場合の適切なエラー処理を含める

> 開発環境と本番環境の違いをどう示すかは自由に実装してよい。ただし、プログラムをテストしたときに出力で違いが見えなければならない。

### 設定の要件

プログラムは次の設定変数を扱うこと。

- `MATRIX_MODE` — "development" または "production"
- `DATABASE_URL` — データ保存先の接続文字列
- `API_KEY` — 外部サービス用の秘密鍵
- `LOG_LEVEL` — ログの詳細度
- `ZION_ENDPOINT` — レジスタンスのネットワークの URL

> 本物の秘密情報を決してバージョン管理にコミットしないこと！ `.env` ファイルは `.gitignore` に入れておくこと。その理由を説明できなければならない。

### 使い方の例

**設定なしでテストする**

```
$> python3 oracle.py
# デフォルト値や、設定が欠けていることの警告を表示するはず
```

**`.env` ファイルを使う**

```
$> cp .env.example .env
$> # .env を自分の値で編集する
$> python3 oracle.py
# .env ファイルから設定を読み込むはず
```

**環境変数で上書きする**

```
$> MATRIX_MODE=production API_KEY=secret123 python3 oracle.py
# .env ファイルより環境変数を優先して使うはず
```

### 期待される出力の例

```
$> python oracle.py
ORACLE STATUS: Reading the Matrix...
Configuration loaded:
Mode: development
Database: Connected to local instance
API Access: Authenticated
Log Level: DEBUG
Zion Network: Online
Environment security check:
[OK] No hardcoded secrets detected
[OK] .env file properly configured
[OK] Production overrides available
The Oracle sees all configurations.
```

---

## 第 VII 章 提出とピアレビュー

> 「道を知っていることと、その道を歩くことは違う」 — モーフィアス

通常どおり、課題を自分の Git リポジトリに提出すること。ピアレビューでは、リポジトリ内の成果物のみがレビューされる。ファイル名が正しいか、ためらわず再確認すること。

ピアレビューでは、次のことを示す。

- 仮想環境への理解と、それが重要な理由
- 依存関係管理における pip と Poetry の違い
- 環境変数がアプリケーションを安全で設定しやすいものに保つ仕組み
- これらの概念を他の学習者に説明できる能力

覚えておくこと。目的はコードを動かすことだけではない。これらの道具の背後にある「なぜ」を理解することである。データエンジニアリングの現実世界では、これらのスキルがシステムを安全に、保守しやすく、スケーラブルに保ってくれる。

> 「現実世界へようこそ」 — モーフィアス
