# 表示の穴埋め ヒント

穴埋め版：`answers_bk/maze_display_scaffold.py`（穴は `___A___` 〜 `___M___` の 13 個）。使うときは `htakumi/display/maze_display.py` にコピーしてから埋める
手順で進める場合：`answers_bk/display_steps.md`
答え：`answers_bk/maze_display.py`（埋め終わるまで開かない）
元のファイル：`answers_bk/maze_display_before.py`（`try` / `finally` を足した版）

ヒントは2段。まず「ヒント1」だけ読む。それでも分からなければ「ヒント2」。

## 確かめ方

`htakumi/` の中で：

```bash
python3 test_display.py                  # メニューが出る。1〜4 を試す
flake8 display/maze_display.py
mypy display --strict --cache-dir=/dev/null
```

穴が残っていると `NameError: name '___A___' is not defined` で止まる。止まった穴から埋めればよい。

## おすすめの順番

| 順 | 穴 | 関数 | これが埋まると |
|---|---|---|---|
| 1 | M | 定数 | — |
| 2 | A・B・C・D | `read_output` | ファイルが読めて、今の `ValueError` が消える |
| 3 | E・F・G・H | `build_canvas` | 迷路と「42」が描ける |
| 4 | I | `route_points` | 経路が描ける |
| 5 | L・J・K | `run_menu` | メニューが全部動く |

---

## 定数

### M：4辺とも壁のセルの値

- ヒント1：N=1, E=2, S=4, W=8。全部閉じていたら？
- ヒント2：16進で1文字にすると `F`。10進では？

## read_output（ファイルを読む）

`text.splitlines()` のあと、`lines` はこうなっている（`output_example.txt` の場合）：

```
['D515555553', ..., 'C7C5455556', '', '0,0', '9,6', 'EEEEEEEEESSSSWSES']
  ↑ 0                ↑ 6          ↑ 7  ↑ 8
```

### A：空行の位置

- ヒント1：リストの中から、ある値が「何番目にあるか」を返すメソッド
- ヒント2：探す値は空文字。見つからないときは `ValueError` になる（だから `try` の中にある）

### B：迷路の行

- ヒント1：リストの「先頭から、空行の手前まで」
- ヒント2：スライス `lines[開始:終了]`。終了の位置は含まれない

### C：空行のあと

- ヒント1：「空行の次から、最後まで」
- ヒント2：空行の位置は `blank`。その次は？ 最後までなら終了は省略できる

### D：16進の1文字を数に

- ヒント1：`int()` は2つ目の引数で「何進数か」を指定できる
- ヒント2：`int("F", ?)` が 15 になるように

## build_canvas（絵の色を決める）

セル `(x, y)` は、絵の上では `(2y+1, 2x+1)` に来る。壁は、その間の偶数の位置。

```
絵の列:  0  1  2  3  4
行 0    ■  ■  ■  ■  ■
行 1    ■ (0,0) ?(1,0) ■      ? = セル(0,0)の東の壁
行 2    ■  ?  ■  ?  ■      ? = セルの南の壁
```

### E：絵の行の数

- ヒント1：列の数は同じ行の左側で `2 * width + 1` と書いてある
- ヒント2：行は高さで決まる

### F：セルの、絵の上での列

- ヒント1：行のほう（左側）は `2 * y + 1`
- ヒント2：列は x で決まる

### G：東の壁があるか

- ヒント1：セルの値と、東のビットを `&` すると、壁があれば 0 以外になる
- ヒント2：東のビットは `Direction.EAST.value`（= 2）。すぐ下の南の行と同じ形

### H：南の壁の、絵の上での行

- ヒント1：東の壁はセルの1つ右（`cx + 1`）だった
- ヒント2：南はセルの1つ下

## route_points（経路の位置）

### I：進もうとした方向に壁があるか

- ヒント1：今いるセルは `data.grid[y][x]`、進む方向は `direction`
- ヒント2：G と同じ「`&` でビットを見る」形。`direction.value` を使う

## run_menu（メニュー）

### L：入力が終わった / 中断されたときの例外

- ヒント1：Ctrl-D で `input()` が出す例外と、Ctrl-C で出る例外の2つ
- ヒント2：2つ以上を受けるときは、タプル `(A, B)` で書く

### J：経路の表示 / 非表示を切り替える

- ヒント1：True なら False に、False なら True に
- ヒント2：`if` を使わずに1語で書ける

### K：壁の色を次へ（最後まで来たら最初へ）

- ヒント1：`color_index` を1増やす。でも `len(WALL_COLORS)` になったら 0 に戻したい
- ヒント2：割り算の余り `%`

---

## 埋め終わったら試すこと

- [ ] `python3 test_display.py`：入口（紫）・出口（赤）・経路（緑）・「42」（灰色）が見える
- [ ] 2 で経路が消える / 出る、3 で壁の色が変わる、9 や空 Enter でメッセージ
- [ ] Ctrl-D と Ctrl-C で Traceback が出ない。終わったあとターミナルの色が戻っている
- [ ] 崩れたファイルを `output_bad_〇〇.txt` で作って `python3 -c "from display import display; display('output_bad_〇〇.txt')"` → `Error:` が出て止まる
- [ ] flake8 と mypy がエラー 0

## 埋めたあとに説明できるようにすること（評価対策）

- なぜ `os.path.isfile()` を先に見るのか（`/dev/zero` やディレクトリ）
- なぜ `f.read(MAX_FILE_SIZE + 1)` と上限を付けるのか
- なぜ `int(c, 16)` の前に `HEX_DIGITS` で確かめるのか（`int()` は全角やアラビア数字も通す）
- `raise ... from None` の `from None` は何をしているか
- `display()` の `finally` が無いと何が起きるか
