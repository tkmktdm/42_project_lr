# Module 04 Data Archivist — 要点だけ版

テーマは**ファイル操作**（開く・読む・書く・閉じる）と、**標準入出力**・**`with` 文**。原文は [en.subject.pdf](en.subject.pdf)、全訳は [ja.subject.md](ja.subject.md)。

## 全問共通ルール

- Python 3.10 以上、flake8 が通ること、全関数に型ヒントを付けて mypy で確認すること
- **落ちない**こと（ファイルがない・権限がない、などは `try` / `except` で処理する）
- `str` / `int` / `float` / `list` / `dict` / `set` / `tuple` は、メソッドも含めて全問で使ってよい
- それ以外の組み込み関数は、**その問題の使用可能リストにあるものだけ**
- **`with` 文は ex3 から**。ex0〜ex2 では `open()` → `close()` を自分で書く
- 出力の形は実行例に合わせる。中身が同じなら、メッセージの言い回しは変えてもよい

| ex | 導入されるもの | 使用可能 |
|---|---|---|
| 0 | ファイルを開いて読む | `import sys` `sys.argv` `len()` `open()` `import typing` `typing.IO` `io.read()` `io.close()` `print()` |
| 1 | ファイルに書く | ex0 ＋ `io.write()` `input()` |
| 2 | stdin / stdout / stderr | ex1 − `input()` ＋ `sys.stdin` `sys.stdout` `sys.stderr` `io.readline()` `io.flush()` |
| 3 | `with` 文 | `open()` `read()` `write()` `print()` |

試すときに使うファイル: [ancient_fragment.txt](ancient_fragment.txt)（このフォルダで実行する）

```
$> cd cursus/circle2/pythonModule04
$> python3 42_develop/ex0/ft_ancient_text.py ancient_fragment.txt
```

---

## ex0 `ex0/ft_ancient_text.py` — ファイルの中身を cat のように表示する

- 引数のファイル名を開いて、中身を `---` で挟んで表示する。最後に閉じたことを表示する
- 引数がファイル名1つでなければ Usage を表示する
- 開けないとき（ない・権限がない）は、エラーの中身をそのまま表示して終わる
- **考えておくこと:** `open()` が返すのは何の型か（`typing.IO`）

```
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

## ex1 `ex1/ft_archive_creation.py` — 加工して別のファイルに保存する

ex0 のコードに、次を足す。

1. 各行の末尾に `#` を付けた内容を作って表示する
2. 保存先のファイル名を `input()` で聞く。**空なら保存しない**
3. ファイル名があれば保存する。**すでにあるファイルは中身を置き換える**

```
Transform data:
---
[FRAGMENT 001] Digital preservation protocols established 2087#
[FRAGMENT 002] Knowledge must survive the entropy wars#
[FRAGMENT 003] Every byte saved is a victory against oblivion#
---
Enter new file name (or empty):
Not saving data.
```

```
Enter new file name (or empty): new_fragment.txt
Saving data to 'new_fragment.txt'
Data saved in file 'new_fragment.txt'.
```

---

## ex2 `ex2/ft_stream_management.py` — 標準エラー出力と標準入力を使う

ex1 のコードを、次のように変える。

- 例外のエラーメッセージは、標準出力ではなく**標準エラー出力（stderr）**に、`[STDERR]` を付けて出す
- **`input()` を使わずに**、`sys.stdin` から入力を読む

```
$> python3 ft_stream_management.py foo
=== Cyber Archives Recovery & Preservation ===
Accessing file 'foo'
[STDERR] Error opening file 'foo': [Errno 2] No such file or directory: 'foo'
```

```
Enter new file name (or empty): /etc/passwd
Saving data to '/etc/passwd'
[STDERR] Error opening file '/etc/passwd': [Errno 13] Permission denied: '/etc/passwd'
Data not saved.
```

- 確かめ方: `2>/dev/null` を付けると `[STDERR]` の行だけ消える。`2>&1 >/dev/null` だと `[STDERR]` の行だけ残る

---

## ex3 `ex3/ft_vault_security.py` — with 文で安全に読み書きする

| 作るもの | やること |
|---|---|
| `secure_archive(ファイル名, 操作, 内容)` | 読み込み・書き込みをして、`(成功したか, 文字列)` のタプルを返す |

- 引数: ファイル名（必須）、操作（読む / 書く。`int` か `str` かは自由。省略可）、書き込む内容（省略可）
- 返す文字列: 成功ならファイルの中身か成功メッセージ、失敗ならエラーメッセージ
- **`with` 文は、エラーが起きても自動でファイルを閉じる**
- **評価で確認される:** 関数の形（引数と戻り値）がこの要件どおりか

```
$> python3 ft_vault_security.py
=== Cyber Archives Security ===
Using 'secure_archive' to read from a nonexistent file:
(False, "[Errno 2] No such file or directory: '/not/existing/file'")
Using 'secure_archive' to read from an inaccessible file:
(False, "[Errno 13] Permission denied: '/etc/master.passwd'")
Using 'secure_archive' to read from a regular file:
(True, '[FRAGMENT 001] Digital preservation protocols established 2087\n[FRAGMENT 002] ...\n')
Using 'secure_archive' to write previous content to a new file:
(True, 'Content successfully written to file')
```

---

## 評価で聞かれること

- ファイル操作の説明（開く → 読む / 書く → 閉じる、モード `"r"` と `"w"` の違い）
- エラー処理の実演（ない・権限がない、をその場で試す）
- `with` 文の動作（閉じ忘れがなくなる、例外が起きても閉じられる）
