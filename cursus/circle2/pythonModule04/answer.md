# Python Module 04 — Data Archivist 評価対策

- 基準は `en.subject.pdf`（Version 3.0）。食い違ったら PDF の原文を見せる
- 行番号は `42_develop/exN/` の提出コードのもの
- 実行結果は macOS / Python 3.12.8 で確認したもの

---

## 0. 評価前の準備

| やること | 理由 |
|---|---|
| 各 `exN/` に `ancient_fragment.txt` を置いてから実行する | 提出物ではないので、リポジトリには入れない（PDF p.14「submit only the files requested」）。ex3 は無いと「通常ファイルの読み込み」が False になる |
| `cd exN` してから実行する | Usage の表示が `sys.argv[0]` なので、`python3 ex0/ft_ancient_text.py` だと `Usage: ex0/ft_ancient_text.py <file>` になる |
| 評価後に `new_fragment.txt` などを消す | ex1〜ex3 を実行すると、その場所にファイルが作られる |

`ancient_fragment.txt` の中身（PDF p.7 の `cat` の結果と同じ）:

```
[FRAGMENT 001] Digital preservation protocols established 2087
[FRAGMENT 002] Knowledge must survive the entropy wars
[FRAGMENT 003] Every byte saved is a victory against oblivion
```

---

## 1. PDF の根拠集（指摘されたら見せる）

### 1-1. 名前について

| 指摘されそうなこと | PDF の原文 | 答え |
|---|---|---|
| 「関数名が `ft_ancient_text` じゃない」 | p.6 `Exercise0 / ft_ancient_text / Directory: ex0/ / Files to Submit: ft_ancient_text.py` | `ft_ancient_text` は課題名で、指定されているのはディレクトリとファイル名だけです。ex0〜ex2 では関数名の指定はありません。 |
| 「関数名を指定どおりにしているか」 | p.12 `Create a function secure_archive() that ...` | 関数名が指定されているのは ex3 の `secure_archive` だけで、そのとおりにしています（ex3 4行目）。 |
| ディレクトリ・ファイル名 | p.6 / p.8 / p.10 / p.12 の `Directory:` と `Files to Submit:` | `ex0/ft_ancient_text.py`、`ex1/ft_archive_creation.py`、`ex2/ft_stream_management.py`、`ex3/ft_vault_security.py` です。 |
| 「action は int じゃないの？」 | p.12 `an optional int or str (your choice) that indicates the action to perform (read or write)` | int か str かは自由と書いてあるので、str（`"read"` / `"write"`）を選びました。 |

### 1-2. 出力について

| 指摘されそうなこと | PDF の原文 | 答え |
|---|---|---|
| 「PDF と表示が1文字でも違う」 | p.5 III.2 `Each exercise provides terminal examples showing the suggested output format. While the core structure must be maintained, you may customize messages to reflect your understanding of the file operations, as long as the essential information is preserved.` | 実行例は「suggested output format（推奨の形）」です。構造と必要な情報が保たれていれば、メッセージは変えてよいと書いてあります。 |
| 「PDF の画像では `---` の前後に空行がある」 | 同上（p.7, p.9, p.11, p.13 の画像。PDF のテキストには空行が無い） | 画像の見た目の違いで、III.2 にあるとおり構造（ヘッダ → `---` → 中身 → `---` → フッタ）は同じです。 |
| 「Error reading file は PDF に無い」 | p.6 `You need to handle the various failure cases (nonexistent files, inaccessible files, etc.).` | `etc.` とあるので、開けても読めないファイル（バイナリなど）も処理しています。メッセージは III.2 の範囲で追加しました。 |
| 「ex1 の Data not saved. は PDF の ex1 に無い」 | p.9 `Save the new content if a file name is provided and display a new ending message` / p.11（ex2 の実行例に `Data not saved.` がある） | ex2 の実行例と同じ終わり方にそろえています。 |
| 「ex2 の Usage まで stderr なのはなぜ」 | p.10 `Print error messages resulting from exceptions to the error output stream` | 例外のメッセージは必ず stderr に出しています。Usage は例外ではありませんが、エラーの一種なのでそろえました。PDF に禁止する記述はありません。 |
| 「ex3 の 2つ目が PDF と違う」 | p.13 `(False, "[Errno 13] Permission denied: '/etc/master.passwd'")` | `/etc/master.passwd` は macOS だけにあるファイルなので、Linux で同じ意味になる `/etc/shadow` を使っています（→ 4章 ex3 の注意を参照）。 |

### 1-3. ルールについて

| 指摘されそうなこと | PDF の原文 | 答え |
|---|---|---|
| `with` を ex0〜ex2 で使っていないか | p.5 `the use of the with statement will be introduced in exercise 3. You must not use it before then.` | `grep -n with 42_develop/ex*/*.py` で見せると、ex3 の9行目と12行目だけです。 |
| ex3 で `str()` を使っている（許可は `open(), read(), write(), print()` だけ） | p.5 `The following standard types and collections are allowed, along with all their associated methods and constructors: str, int, float, list, dict, set, tuple.` | `str` などの標準型はコンストラクタも使ってよいと書いてあります。 |
| ex0 で `str.splitlines()` / `endswith()` を使っている | 同上 | `str` のメソッドなので使えます。 |
| 型ヒント・mypy | p.5 `All functions and methods must include type hints. Check this using mypy.` | 全関数に付けていて、`mypy --strict` で4ファイルとも Success です。 |
| クラッシュしないこと | p.5 `Your functions should handle exceptions gracefully to avoid crashes.` | ファイル操作の例外はすべて捕まえています（2章の表を参照）。 |
| 余計なファイル | p.14 `You need to submit only the files requested by the project specification.` | リポジトリにはこの4ファイルだけです。 |

---

## 2. 総合チェック

| 確認項目 | 答え（1文） | 見せるもの |
|---|---|---|
| Python バージョン | 3.10 以降が必要で、3.12.8 で動かしています。 | `python3 --version` |
| flake8 | エラーは0件です。 | `flake8 .` → 出力なし |
| mypy | 4ファイルとも Success です。 | `mypy --strict --cache-dir=/dev/null exN/*.py` |
| キャッシュが残っていない | `__pycache__` などはリポジトリにありません。 | `git status`、`ls -a` |

---

## 3. 嫌がらせテストの判定のしかた

| 判定 | 意味 | 答え方 |
|---|---|---|
| ✅ 対応済み | 例外を捕まえて、メッセージを出して終わる | 「〜で捕まえています」と行番号を見せる |
| 📄 仕様どおり | PDF の要件どおりの動き（cat と同じ、上書きする、など） | PDF の原文を見せる |
| ⚠️ 弱点 | トレースバックが出る | 「ファイル操作とは別の原因です」と説明する。直すならどこを変えるかも答えられるようにしておく |

---

## 4. Exercise ごと

### Ex0 — Ancient Text Recovery（ft_ancient_text.py）

| 確認項目 | 答え（1文） | 見せる場所 |
|---|---|---|
| 引数なし | Usage を出して終わります。 | 7-9行目 |
| 存在しないファイル | `open()` の `OSError` を捕まえて `[Errno 2]` を出します。 | 13-17行目 |
| 権限のないファイル | 同じ except で `[Errno 13]` になります。 | `/etc/master.passwd` |
| 正常なファイル | `read()` で全部読んで、`---` で挟んで表示します。 | 19行目, 25-30行目 |
| close | `finally` で、読み込みに失敗しても必ず閉じます。 | 23-24行目 |

**Q. `open()` が返すデータの型は？**（p.6 の問い）
A. テキストモードなら `io.TextIOWrapper` です。型ヒントには許可されている `typing.IO[str]` を使っています（14行目）。`"rb"` で開くと `BufferedReader` になって、`read()` は `bytes` を返します。

**追加で聞かれそうな質問**
- try を2つに分けているのはなぜ？ → open が失敗したときは閉じるファイルが無いからです。open が成功したときだけ `finally` で close します。
- `OSError` だけでいいの？ → `FileNotFoundError`、`PermissionError`、`IsADirectoryError` は全部 `OSError` のサブクラスです。文字コードのエラーは別なので、`UnicodeDecodeError` も指定しています。
- 27-28行目は？ → 最後に改行が無いファイルでも、`---` が同じ行にくっつかないようにしています。
- except の中で return しても close される？ → されます。関数を抜ける前に `finally` が実行されます。

**嫌がらせテスト（実行済み）**

| 入力 | 結果 | 判定 |
|---|---|---|
| 引数なし / 引数2つ | `Usage: ft_ancient_text.py <file>` | ✅ |
| `foo` | `[Errno 2] No such file or directory` | ✅ |
| `/etc/master.passwd`、`chmod 000` したファイル | `[Errno 13] Permission denied` | ✅ |
| `/tmp`（ディレクトリ） | `[Errno 21] Is a directory` | ✅ |
| `""`（空文字） | `[Errno 2] No such file or directory: ''` | ✅ |
| 300文字のファイル名 | `[Errno 63] File name too long` | ✅ |
| シンボリックリンクのループ | `[Errno 62] Too many levels of symbolic links` | ✅ |
| `/bin/ls`（バイナリ）、Latin-1 のファイル | `Error reading file ...: 'utf-8' codec can't decode ...` | ✅ |
| 空のファイル、`/dev/null` | `---` が2行続く | ✅ |
| 最後に改行が無いファイル | 改行を補って `---` を出す | ✅ |
| 空白を含むファイル名 | そのまま読める | ✅ |
| `/dev/urandom` | 終わらない（Ctrl-C で止める） | 📄 `cat /dev/urandom` と同じ動き。p.6 `display them as the cat command would` |
| `python3 ex0/ft_ancient_text.py`（別の場所から実行） | `Usage: ex0/ft_ancient_text.py <file>` | 📄 `sys.argv[0]` は実行したときのパスそのものです |

**ライブコーディング**
1. 行番号を付けて表示して、最後に行数も出す（26-28行目を置き換える。`enumerate` は許可されていないのでカウンタを使う）
   ```python
   count = 0
   for line in content.splitlines():
       count += 1
       print(f"{count}: {line}")
   print("---")
   print(f"{count} lines")
   ```
   確認: `1: [FRAGMENT 001] ...` から `3 lines` まで表示 / flake8 OK / mypy --strict OK

---

### Ex1 — Archive Creation（ft_archive_creation.py）

| 確認項目 | 答え（1文） | 見せる場所 |
|---|---|---|
| ex0 のコードを使っている | ex0 の処理を `read_archive()` に切り出して、内容を返すようにしました。 | 6-26行目 |
| 各行の末尾に `#` | `splitlines()` で行に分けて、それぞれに `"#\n"` を付けています。 | 29-33行目 |
| 新しい内容を表示 | `Transform data:` の後に `---` で挟んで表示します。 | 65-68行目 |
| 空なら保存しない | 空文字のときは `Not saving data.` を出して終わります。 | 73-75行目 |
| 作成 / 上書き | `"w"` モードなので、無ければ作って、あれば上書きします。 | 39行目（p.8 `Create the file or replace it if it already exists.`） |
| 書き込みのエラー | open の失敗も write / close の失敗も捕まえて `Data not saved.` を出します。 | 38-52行目 |

**Q. 書き込みのところで try が二重なのはなぜ？**
A. 内側の `finally` で、write が失敗しても必ず close するためです。外側の `except` は close のときのエラーも捕まえます。書き込みはバッファされるので、実際にディスクへ書かれるのは close のときになることがあります。

**追加で聞かれそうな質問**
- `"w"` と `"a"` の違いは？ → `"w"` は空にしてから書き込み、`"a"` は末尾に追記します。PDF に「replace」とあるので `"w"` です。
- Ctrl-D を押したら？ → `input()` が `EOFError` を出すので、捕まえて空入力と同じ扱いにしています（71-72行目）。
- 戻り値が `str | None` なのはなぜ？ → 失敗したことを `None` で伝えて、呼び出し側（62-63行目）で止めるためです。

**嫌がらせテスト（実行済み）**

| 入力 | 結果 | 判定 |
|---|---|---|
| 保存先に Enter だけ | `Not saving data.` | ✅ |
| Ctrl-D | `Not saving data.` | ✅ 71行目 |
| 既にあるファイル名 | 上書きされる | 📄 p.8 `replace it if it already exists` |
| 読み込んだファイルと同じ名前（`ancient_fragment.txt`） | 元のファイルが `#` 付きで上書きされる | 📄 同上。読み込みは先に終わって close 済みなので、壊れたりはしない |
| `/etc/passwd` | `[Errno 13]` → `Data not saved.` | ✅ |
| 読み取り専用のファイル（`chmod 444`） | `[Errno 13]` → `Data not saved.` | ✅ |
| `/tmp`（ディレクトリ） | `[Errno 21]` → `Data not saved.` | ✅ |
| `nodir/x.txt`（無いディレクトリの中） | `[Errno 2]` → `Data not saved.` | ✅ |
| 空白だけ / 後ろに空白があるファイル名 | その名前のファイルを作る | 📄 PDF は「empty」のときだけ保存しないと言っている。空白も1文字としてファイル名になる |
| 読み込み元が `chmod 000` | `[Errno 13]` を出して、そこで終わる | ✅ |
| 入力待ちで Ctrl-C | `KeyboardInterrupt` のトレースバック | ⚠️ |

⚠️ Ctrl-C について
- 答え方: 「Ctrl-C はユーザーが自分で中断する操作で、ファイル操作のエラーではありません。Ctrl-D（入力の終わり）は処理しています。」
- 直すなら: 71行目を `except (EOFError, KeyboardInterrupt):` にする

**ライブコーディング**
1. 上書きではなく追記にする → 39行目の `"w"` を `"a"` に変える
2. 末尾に付ける文字を引数で受け取る
   ```python
   # 57-58行目
   if len(sys.argv) != 3:
       print(f"Usage: {sys.argv[0]} <file> <mark>")
   # 29-32行目
   def transform(content: str, mark: str) -> str:
       result = ""
       for line in content.splitlines():
           result += line + mark + "\n"
       return result
   # 64行目
   new_content = transform(content, sys.argv[2])
   ```
   確認: `'!'` を渡すと各行の末尾が `!` になる / flake8 OK / mypy --strict OK

---

### Ex2 — Stream Management（ft_stream_management.py）

| 確認項目 | 答え（1文） | 見せる場所 |
|---|---|---|
| 例外のメッセージは stderr に接頭辞付きで | `print_error()` で `[STDERR] ` を付けて `sys.stderr.write` しています。 | 6-9行目 |
| 本当に stderr か | stdout を捨てるとエラーだけ残り、stderr を捨てるとエラーだけ消えます。 | `python3 ft_stream_management.py foo >/dev/null` と `2>/dev/null` |
| `input()` を使わない | prompt を `sys.stdout.write` で出して、`sys.stdin.readline()` で読んでいます。 | 62-66行目 |
| `/etc/passwd` に保存 | `[STDERR] ... [Errno 13]` の後に `Data not saved.` を出します。 | p.11 の例と同じ |

**Q. 3つの標準ストリームとは？**
A. stdin（fd 0、入力）、stdout（fd 1、通常の出力）、stderr（fd 2、エラー出力）です。分けておくと、`> out.txt` で結果だけ保存しても、エラーは画面に残ります。

**Q. flush は何のため？**
A. stdout はバッファされるので、7行目で先に stdout を出し切ってからエラーを書いて、表示の順番がずれないようにしています。64行目は、改行の無い prompt を入力待ちの前に確実に出すためです。

**追加で聞かれそうな質問**
- `readline()` と `input()` の違いは？ → `readline()` は末尾の `\n` も付いて返ってくるので、`rstrip("\n")` で取っています。EOF では例外ではなく `""` が返るので、Ctrl-D はそのまま空入力と同じ扱いになります。
- `print(..., file=sys.stderr)` ではだめ？ → それでもいいです。許可リストにある `sys.stderr` と `io.write()` を使っています。

**嫌がらせテスト（実行済み）**

| 入力 | 結果 | 判定 |
|---|---|---|
| `foo >/dev/null` | `[STDERR] Error opening file 'foo': ...` だけ表示される | ✅ |
| `foo 2>/dev/null` | ヘッダと `Accessing file 'foo'` だけ表示される | ✅ |
| 引数なし | `[STDERR] Usage: ...` | ✅ |
| Ctrl-D / 改行なしで EOF | 空なら `Not saving data.`、文字があればその名前で保存 | ✅ |
| 2行入力（`\n` と `other.txt\n`） | 1行目だけ読むので `Not saving data.` | 📄 1回だけ聞く仕様 |
| `/etc/passwd`、ディレクトリ、無いディレクトリ | ex1 と同じで `[STDERR]` が付く | ✅ |
| パイプで stdout だけ流す（`\| tail`） | `[STDERR]` の行が先に出ることがある | 📄 stdout と stderr は別の流れなので、端末での順番が変わる。コードでは 7行目で flush している |
| 入力待ちで Ctrl-C | トレースバック | ⚠️ ex1 と同じ。直すなら 82行目を try で囲んで `KeyboardInterrupt` を捕まえる |
| `<&-`（stdin を閉じて起動） | `sys.stdin` が `None` になって `AttributeError` | ⚠️ 極端なケース。「標準ストリームそのものが無い状態は、この課題の対象外です」と答える |
| `>&-`（stdout を閉じて起動） | `sys.stdout` が `None` になって `AttributeError` | ⚠️ 同上 |

**ライブコーディング**
1. 接頭辞を `[ERROR]` に変える → 8行目の文字列を変えるだけ
2. ファイル名に `-` を渡したら stdin から読む（74行目を置き換える）
   ```python
   if sys.argv[1] == "-":
       content: str | None = sys.stdin.read()
   else:
       content = read_archive(sys.argv[1])
   ```
   確認: `printf 'hello\nworld\n' | python3 ft_stream_management.py -` → `hello#` と `world#` を表示。stdin は読み終わっているので、prompt はそのまま `Not saving data.` になる / flake8 OK / mypy --strict OK

---

### Ex3 — Vault Security（ft_vault_security.py）

| 確認項目 | 答え（1文） | 見せる場所 |
|---|---|---|
| `with` を使っている | 読み込みも書き込みも `with open(...) as f:` です。 | 9行目, 12行目 |
| 関数名 | `secure_archive` です。 | 4行目 |
| 引数（必須のファイル名、省略できる action と content） | `name` は必須、`action="read"`、`content=""` がデフォルトです。 | 5行目 |
| 戻り値 `(True\|False, str)` | 成功なら `(True, 内容)`、失敗なら `(False, エラーメッセージ)` です。 | 6行目, 10行目, 14行目, 16行目 |
| 実行例どおり | 4つのケースを同じ順番で表示します。 | 20-30行目 |

⚠️ **2つ目のケース（inaccessible file）について**
- 25行目は `/etc/shadow` を使っている。Linux では `[Errno 13] Permission denied` になるが、**macOS には `/etc/shadow` が無いので `[Errno 2] No such file or directory` になる**（確認済み）
- PDF の実行例は `/etc/master.passwd`（macOS のファイル）を使っている
- 評価する PC が Mac なら、先にこう言う: 「Linux 向けに `/etc/shadow` を使っています。Mac にはこのファイルが無いので Errno 2 になります。関数は権限エラーも処理しています」
- その場で見せる: `python3 -c "from ft_vault_security import secure_archive; print(secure_archive('/etc/master.passwd'))"` → `(False, "[Errno 13] Permission denied: '/etc/master.passwd'")`
- 評価前で直せるなら: 25行目を `/etc/master.passwd` にすると、PDF と同じ出力になる（Mac で評価する場合）

**Q. `with` はどう動く？**
A. ブロックに入るときに `__enter__` が呼ばれて、ファイルオブジェクトが `f` に入ります。出るときは、正常に終わっても、例外が起きても、`return` しても、必ず `__exit__` が呼ばれて close されます。10行目は with の中で return していますが、閉じてから返ります。ex0〜ex2 の `try/finally` と同じことを短く書けます。

**追加で聞かれそうな質問**
- `with` があるのに try が要るのはなぜ？ → `with` はファイルを閉じてくれるだけで、例外は止めないからです。open の失敗は except で捕まえて、タプルにして返しています。
- 例外を raise しないでタプルで返す利点は？ → 呼び出し側が try を書かなくても、`result[0]` を見るだけで成功したか分かります。
- `if __name__ == "__main__":` は何のため？ → import したときにはデモを動かさず、`secure_archive` だけを使えるようにするためです。

**嫌がらせテスト（実行済み）**

| 呼び出し | 結果 | 判定 |
|---|---|---|
| `secure_archive("/not/existing/file")` | `(False, "[Errno 2] ...")` | ✅ |
| `secure_archive("/etc/master.passwd")` | `(False, "[Errno 13] ...")` | ✅ |
| `chmod 000` したファイル | `(False, "[Errno 13] ...")` | ✅ |
| `secure_archive("")` | `(False, "[Errno 2] No such file or directory: ''")` | ✅ |
| `secure_archive("/tmp")`（read / write とも） | `(False, "[Errno 21] Is a directory: '/tmp'")` | ✅ |
| `secure_archive("/bin/ls")` | `(False, "'utf-8' codec can't decode ...")` | ✅ 15行目で `UnicodeDecodeError` も捕まえている |
| `secure_archive("nodir/x", "write", "a")` | `(False, "[Errno 2] ...")` | ✅ |
| `secure_archive("/etc/master.passwd", "write", "x")` | `(False, "[Errno 13] ...")` | ✅ |
| `secure_archive("f", "READ")` / `"delete"` | `(False, "Unknown action 'READ'")` | ✅ 17行目 |
| `secure_archive("f", 1)` | `(False, "Unknown action '1'")`。クラッシュはしないが、mypy は型エラーにする | 📄 action は str を選んだ（p.12 `int or str (your choice)`） |
| `secure_archive("f", "write")`（content なし） | 空のファイルを作って True | 📄 content は省略可能（p.12 `another optional string`） |
| `secure_archive("f", "read", "x")` | content は無視して読み込む | 📄 |
| `import ft_vault_security` | 何も表示されない | ✅ 33行目 |

**ライブコーディング**
1. 追記（append）を足す（14行目の後に入れる）
   ```python
   if action == "append":
       with open(name, "a") as f:
           f.write(content)
       return (True, "Content successfully appended to file")
   ```
   確認: write `a\n` → append `b\n` → read で `(True, 'a\nb\n')` / flake8 OK / mypy --strict OK

---

## 5. 弱点まとめ

| 弱点 | どこ | 答え方 | 直すなら |
|---|---|---|---|
| Mac だと ex3 の2つ目が Errno 2 | ex3 25行目 | 4章 ex3 の注意を見る | `/etc/master.passwd` にする |
| 入力待ちの Ctrl-C でトレースバック | ex1 70行目、ex2 82行目 | ユーザーの中断で、ファイル操作のエラーではない | `KeyboardInterrupt` を捕まえる |
| stdin / stdout を閉じて起動すると落ちる | ex1・ex2 | 標準ストリームが無い状態は課題の対象外 | `sys.stdin is None` を確認する（ここまでは不要） |
