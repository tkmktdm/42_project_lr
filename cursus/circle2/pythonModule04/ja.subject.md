# Data Archivist

**サイバーアーカイブにおけるデジタル保存**

> **概要:** ファイル操作を身につけ、データストリームを管理し、情報を守る堅牢なアーカイブシステムを作って、デジタルの知識を保存する。
>
> **バージョン:** 3.0

原文: [en.subject.pdf](en.subject.pdf)。実行例の入出力、クラス名、関数名、ファイル名、指定の文字列は原文のまま記載している。解釈に迷う場合は原文を優先すること。

## 目次

- [第 I 章 はじめに](#第-i-章-はじめに)
- [第 II 章 AI に関する指示](#第-ii-章-ai-に関する指示)
- [第 III 章 共通の指示](#第-iii-章-共通の指示)
- [第 IV 章 Exercise 0: Ancient Text Recovery](#第-iv-章-exercise-0-ancient-text-recovery)
- [第 V 章 Exercise 1: Archive Creation](#第-v-章-exercise-1-archive-creation)
- [第 VI 章 Exercise 2: Stream Management](#第-vi-章-exercise-2-stream-management)
- [第 VII 章 Exercise 3: Vault Security](#第-vii-章-exercise-3-vault-security)
- [第 VIII 章 提出と評価](#第-viii-章-提出と評価)

---

## 第 I 章 はじめに

**サイバーアーカイブへようこそ！**

2087 年、人類の最大の宝は金でもダイヤモンドでもない。データである。古代のミームから量子アルゴリズムまで、あらゆるデジタルの知識が広大なサイバーアーカイブに保存されている。しかし、データは壊れやすい。適切に保存しなければ、デジタルの虚空へ永遠に消えてしまう。

そこであなたの出番である。データアーキビストとしてのあなたの任務は、ファイル操作という古代の技を身につけ、どんな知識も決して失われないようにすることである。

道具はシンプルだが強力である。データ保管庫を開き、中身を読み、新しいアーカイブを書き込み、そして何より重要なのは、貴重な情報を失わずに想定外の事態を処理する能力である。

アーカイブはあなたを頼りにしている！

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

## 第 III 章 共通の指示

### III.1 全般的なルール

- すべてのプログラムは **Python 3.10 以降**で書くこと。
- コードは **flake8** リンタの基準に従うこと。
- すべての関数とメソッドに型ヒントを付けること。**mypy** で確認すること。
- 関数は例外をうまく処理し、クラッシュしないようにすること。
- 成果物は割り当てられた Git リポジトリに提出すること。
- このリポジトリ内の内容のみが評価される。

> **上級者への注意:** `with` 文は Exercise 3 で導入される。それより前の課題では使ってはならない。

> 次の標準型とコレクションは、関連するすべてのメソッドとコンストラクタとともに使用できる: `str`、`int`、`float`、`list`、`dict`、`set`、`tuple`。

### III.2 出力の仕様

各課題には、推奨される出力形式を示すターミナルの例がある。中心となる構造は維持しなければならないが、本質的な情報が保たれている限り、ファイル操作への理解を反映するようにメッセージを変えてもよい。

---

## 第 IV 章 Exercise 0: Ancient Text Recovery

| 項目 | 内容 |
| --- | --- |
| 課題名 | `ft_ancient_text` |
| ディレクトリ | `ex0/` |
| 提出ファイル | `ft_ancient_text.py` |
| 使用可能 | `import sys`, `sys.argv`, `len()`, `open()`, `import typing`, `typing.IO`, `io.read()`, `io.close()`, `print()` |

**任務説明:** アーカイブは、保管庫 7 で古代のデータの断片を発見した。データアーキビストとしての最初の任務は、この貴重な情報がさらに劣化する前に復元することである。

コマンドラインからファイル名を受け取り、そのファイルの内容を読んで `cat` コマンドのように表示すること。例のように、いくつかのヘッダとフッタを付けること。さまざまな失敗のケース（存在しないファイル、アクセスできないファイルなど）を処理する必要がある。

> `open()` が返すデータの型は何だろうか。

**実行例:**

```
$> cat ancient_fragment.txt
[FRAGMENT 001] Digital preservation protocols established 2087
[FRAGMENT 002] Knowledge must survive the entropy wars
[FRAGMENT 003] Every byte saved is a victory against oblivion
$> python3 ft_ancient_text.py
Usage: ft_ancient_text.py <file>
$> python3 ft_ancient_text.py foo
=== Cyber Archives Recovery ===
Accessing file 'foo'
Error opening file 'foo': [Errno 2] No such file or directory: 'foo'
$> python3 ft_ancient_text.py /etc/master.passwd
=== Cyber Archives Recovery ===
Accessing file '/etc/master.passwd'
Error opening file '/etc/master.passwd': [Errno 13] Permission denied: '/etc/master.passwd'
$> python3 ft_ancient_text.py ancient_fragment.txt
=== Cyber Archives Recovery ===
Accessing file 'ancient_fragment.txt'
---
[FRAGMENT 001] Digital preservation protocols established 2087
[FRAGMENT 002] Knowledge must survive the entropy wars
[FRAGMENT 003] Every byte saved is a victory against oblivion
---
File 'ancient_fragment.txt' closed.
```

---

## 第 V 章 Exercise 1: Archive Creation

| 項目 | 内容 |
| --- | --- |
| 課題名 | `ft_archive_creation` |
| ディレクトリ | `ex1/` |
| 提出ファイル | `ft_archive_creation.py` |
| 使用可能 | `import sys`, `sys.argv`, `len()`, `open()`, `import typing`, `typing.IO`, `io.read()`, `io.write()`, `io.close()`, `print()`, `input()` |

**任務説明:** データの復元、お見事！ 次の任務は、新しいアーカイブの項目を作って、新しい保存プロトコルを確立することである。

前の課題で作ったコードを使うこと。スクリプトの最後で、コードを次のように改良すること。

- 各行の末尾に特別なアーカイブ文字（`#` 文字）を付ける（2087 年との互換性のため、としておこう）
- 新しい内容を表示する
- 保存先のファイル名をユーザーに尋ねる。空のままにすれば何も保存しない
- ファイル名が入力されたら新しい内容を保存し、新しい終了メッセージを表示する

ファイルを作成すること。すでに存在する場合は置き換えること。

**実行例:**

```
$> python3 ft_archive_creation.py ancient_fragment.txt
=== Cyber Archives Recovery & Preservation ===
Accessing file 'ancient_fragment.txt'
---
[FRAGMENT 001] Digital preservation protocols established 2087
[FRAGMENT 002] Knowledge must survive the entropy wars
[FRAGMENT 003] Every byte saved is a victory against oblivion
---
File 'ancient_fragment.txt' closed.
Transform data:
---
[FRAGMENT 001] Digital preservation protocols established 2087#
[FRAGMENT 002] Knowledge must survive the entropy wars#
[FRAGMENT 003] Every byte saved is a victory against oblivion#
---
Enter new file name (or empty):
Not saving data.
$> python3 ft_archive_creation.py ancient_fragment.txt
=== Cyber Archives Recovery & Preservation ===
Accessing file 'ancient_fragment.txt'
---
[FRAGMENT 001] Digital preservation protocols established 2087
[FRAGMENT 002] Knowledge must survive the entropy wars
[FRAGMENT 003] Every byte saved is a victory against oblivion
---
File 'ancient_fragment.txt' closed.
Transform data:
---
[FRAGMENT 001] Digital preservation protocols established 2087#
[FRAGMENT 002] Knowledge must survive the entropy wars#
[FRAGMENT 003] Every byte saved is a victory against oblivion#
---
Enter new file name (or empty): new_fragment.txt
Saving data to 'new_fragment.txt'
Data saved in file 'new_fragment.txt'.
$> cat new_fragment.txt
[FRAGMENT 001] Digital preservation protocols established 2087#
[FRAGMENT 002] Knowledge must survive the entropy wars#
[FRAGMENT 003] Every byte saved is a victory against oblivion#
```

---

## 第 VI 章 Exercise 2: Stream Management

| 項目 | 内容 |
| --- | --- |
| 課題名 | `ft_stream_management` |
| ディレクトリ | `ex2/` |
| 提出ファイル | `ft_stream_management.py` |
| 使用可能 | `import sys`, `sys.argv`, `sys.stdin`, `sys.stdout`, `sys.stderr`, `len()`, `open()`, `import typing`, `typing.IO`, `io.read()`, `io.readline()`, `io.write()`, `io.flush()`, `io.close()`, `print()` |

**任務説明:** アーカイブは、デジタル文明の創設以来動き続けている3つの神聖なデータチャネルを通して運営されている。インターネットそのものより古いこれらのチャネルを使いこなせ！

前の課題で作ったコードを使うこと。次のように更新すること。

- 例外によって生じたエラーメッセージを、標準出力ではなく**エラー出力ストリーム**に、分かりやすい接頭辞を付けて表示する（例を参照）
- 組み込み関数 `input()` を使わずにユーザーの入力を受け取る

**実行例:**

```
$> python3 ft_stream_management.py foo
=== Cyber Archives Recovery & Preservation ===
Accessing file 'foo'
[STDERR] Error opening file 'foo': [Errno 2] No such file or directory: 'foo'
python3 ft_stream_management.py ancient_fragment.txt
=== Cyber Archives Recovery & Preservation ===
Accessing file 'ancient_fragment.txt'
---
[FRAGMENT 001] Digital preservation protocols established 2087
[FRAGMENT 002] Knowledge must survive the entropy wars
[FRAGMENT 003] Every byte saved is a victory against oblivion
---
File 'ancient_fragment.txt' closed.
Transform data:
---
[FRAGMENT 001] Digital preservation protocols established 2087#
[FRAGMENT 002] Knowledge must survive the entropy wars#
[FRAGMENT 003] Every byte saved is a victory against oblivion#
---
Enter new file name (or empty): /etc/passwd
Saving data to '/etc/passwd'
[STDERR] Error opening file '/etc/passwd': [Errno 13] Permission denied: '/etc/passwd'
Data not saved.
```

---

## 第 VII 章 Exercise 3: Vault Security

| 項目 | 内容 |
| --- | --- |
| 課題名 | `ft_vault_security` |
| ディレクトリ | `ex3/` |
| 提出ファイル | `ft_vault_security.py` |
| 使用可能 | `open()`, `read()`, `write()`, `print()` |

**任務説明:** 主任アーキビストがあなたの潜在能力に気づき、保管庫のセキュリティ業務へ昇進させた。本物のアーキビストが実力を証明する場所である。

この課題では、ファイルを適切に扱うために **`with` 文（コンテキストマネージャ）**を使う必要がある。`with` 文はエラーが起きても自動でファイルを閉じ、リソースのリークを防ぐ。

任意のファイルに読み書きで安全にアクセスできる関数 `secure_archive()` を作ること。この関数はタプル `(True|False, str)` を返す。真偽値は操作が成功したかどうかを示し、文字列はそれに対応する内容（ファイルの内容またはエラーメッセージ）である。関数は次の引数を受け取る: 必須のファイル名、実行する操作（読み込みまたは書き込み）を示す省略可能な `int` または `str`（どちらにするかは自由）、ファイルに書き込む内容を含む省略可能な文字列。

ディフェンスでは、コードの構造がこれらの要件に合っているかが確認される。

**実行例:**

```
$> python3 ft_vault_security.py
=== Cyber Archives Security ===
Using 'secure_archive' to read from a nonexistent file:
(False, "[Errno 2] No such file or directory: '/not/existing/file'")
Using 'secure_archive' to read from an inaccessible file:
(False, "[Errno 13] Permission denied: '/etc/master.passwd'")
Using 'secure_archive' to read from a regular file:
(True, '[FRAGMENT 001] Digital preservation protocols established 2087\n[FRAGMENT 002] Knowledge must survive the entropy wars\n[FRAGMENT 003] Every byte saved is a victory against oblivion\n')
Using 'secure_archive' to write previous content to a new file:
(True, 'Content successfully written to file')
```

---

## 第 VIII 章 提出と評価

通常どおり、課題を自分の Git リポジトリに提出すること。ディフェンス（評価）では、リポジトリ内の成果物のみが評価される。ファイル名が正しいか、ためらわず再確認すること。

> 評価では、ファイル操作の説明、エラー処理の実演、`with` 文の動作の提示を求められることがある。各課題の背後にある概念を理解しておくこと。

> プロジェクトの仕様で要求されたファイルのみを提出すればよい。ファイル操作への理解を明確に示す、きれいでシンプルなコードに集中すること。
