# A-Maze-ing 分担

2人チームの想定。担当を「再利用する側（mazegen）」と「この課題専用の側（app）」で分ける。境目が subject の要件（独立したモジュール）とそのまま一致するので、結合のときに揉めにくい。

評価では**2人とも全体を説明できる必要がある**。分担は「最初に書く人」を決めるもので、「相手の部分は知らない」ではない。

---

## 担当表

MTG（キックオフ）で「A：パーフェクト + デフォルト」「B：表示全般 + アニメーション」に決定。設定の読み込みと出力ファイルは MTG で決めていないので、仮に B に置いている（要確認）。

| | A：生成担当（パーフェクト + デフォルト） | B：表示担当（表示全般 + アニメーション） |
|---|---|---|
| 担当者 | （記入） | （記入） |
| 主なファイル | `mazegen/generator.py`、`mazegen/__init__.py` | `a_maze_ing.py`、`app/render.py`、`app/config.py`※、`app/output.py`※ |
| 中身 | DFS + BFS を混ぜた生成（Growing Tree）、「42」の配置、PERFECT=True、PERFECT=False の編み込み（行き止まり 0 のボーナス）、3x3 チェック、BFS による最短経路、アニメーション用の通知（下の `on_step`） | ASCII 表示、メニュー（作り直す・経路・色）、生成中のアニメーション（ボーナス）、設定の読み込みと検証※、出力ファイル書き出し※、エラー処理 |
| 周辺 | `pyproject.toml`、`.whl` のビルド、`LICENSE.md` | `Makefile`、`.flake8`、`.gitignore`、`config.txt` |
| README | アルゴリズムと選んだ理由、再利用の説明（使用例） | 設定ファイルの形式、Instructions |
| テスト | 一貫性・完全迷路・3x3・同じシードで同じ結果 | 設定の異常系、出力の形式、メニューの異常入力 |

2人で：README の Description / Resources / チーム管理の節、相互レビュー、`maze_analyzer.py` での最終確認、ディフェンス練習。

### どっちをやるか

- A は アルゴリズム（DFS・BFS・ビット演算）が中心。評価で一番深く突っ込まれる所
- B は 例外処理・入出力・表示が中心。「落ちない」ことの責任を持つ所。数が多い

競プロ経験がある人が A、Web 開発（入力検証・エラー処理）の経験がある人が B だと、それぞれ得意を活かせる。ただし後半の「相互説明」で、苦手側を必ず埋めること。

---

## インターフェース（フェーズ 0 で2人で確定する）

ここが決まっていれば、2人は相手を待たずに作業できる。名前や形を変えるときは、必ず相手に言ってから。

### 座標と方向

- 外に見せる座標は全部 `(x, y)`（x = 列、y = 行）
- 方向のビットは N=1, E=2, S=4, W=8（subject と同じ）

### mazegen 側が提供するもの（A が作る）

```python
class MazeGenerator:
    """Generate a maze on a grid of cells."""

    def __init__(
        self,
        width: int,
        height: int,
        entry: tuple[int, int],
        exit: tuple[int, int],
        perfect: bool,
        seed: int | None = None,
    ) -> None: ...

    def generate(
        self,
        on_step: Callable[[int, int], None] | None = None,
    ) -> None:
        """Build a new maze. Raise ValueError on impossible parameters.

        on_step(x, y) is called each time a wall is opened, so that the
        caller can redraw the maze for an animation.
        """

    @property
    def grid(self) -> list[list[int]]:
        """Walls of each cell, indexed as grid[y][x]. Bit set = closed."""

    @property
    def pattern_cells(self) -> set[tuple[int, int]]:
        """Cells (x, y) of the "42" pattern. Empty if the maze is too small."""

    def solve(self) -> str:
        """Shortest path from entry to exit as a string of N/E/S/W."""
```

- `generate()` を呼ぶたびに迷路を作り直す。作り直し用にシードを変えるのは呼ぶ側（B）
- パラメータがおかしいとき（ENTRY が範囲外、42 に重なる など）は `ValueError` を投げる。メッセージは B がそのまま表示する
- アニメーションは `on_step` で行う。A は壁を開けるたびに `on_step(x, y)` を呼ぶだけで、描画は B が渡す関数の中でやる。mazegen が表示のコードを知らずに済むので、再利用の条件（独立したモジュール）を崩さない
- 「42」が置けないサイズのときに出すメッセージは、A が `pattern_cells` を空にし、B が空かどうか見て表示する（mazegen の中で `print` しない。ライブラリが勝手に出力すると再利用しにくい）

### app 側の中身（B が作る）

```python
@dataclass
class Config:
    width: int
    height: int
    entry: tuple[int, int]
    exit: tuple[int, int]
    output_file: str
    perfect: bool
    seed: int | None


class ConfigError(Exception): ...


def load_config(path: str) -> Config: ...                        # app/config.py
def write_output(path: str, gen: MazeGenerator) -> None: ...     # app/output.py
def run_menu(gen: MazeGenerator, cfg: Config) -> None: ...       # app/render.py
```

### a_maze_ing.py の流れ

```
引数の数を確認
cfg = load_config(argv[1])            ← ConfigError ならメッセージを出して終了
gen = MazeGenerator(cfg の値...)
gen.generate()                        ← ValueError ならメッセージを出して終了
if not gen.pattern_cells: 「42」が置けないメッセージ
write_output(cfg.output_file, gen)    ← OSError ならメッセージを出して終了
run_menu(gen, cfg)                    ← KeyboardInterrupt / EOFError は普通に終了
```

---

## 相手を待たないための仮データ

B は A の完成を待たずに、次の仮クラスで表示と書き出しを作り始められる。

```python
class FakeGenerator:
    """3x3 の固定の迷路を返すだけ。本物ができたら差し替える。"""
    grid = [[0x9, 0x5, 0x3],
            [0xA, 0xD, 0x2],
            [0xC, 0x5, 0x6]]
    pattern_cells: set[tuple[int, int]] = set()

    def generate(self) -> None: ...
    def solve(self) -> str: return "EESS"
```

この 3x3 は外周がすべて閉じていて、壁の一貫性も取れている。`maze_analyzer.py` に通すと `Wall coherence: OK`、全9セルがつながっていて、`(0,0)` から `(2,2)` への最短経路は `EESS`（確認済み）。ループが1つあるので完全迷路でもパックマン用でもないが、表示と書き出しの仮データとしては十分。

A は B の完成を待たずに、`grid` を16進の文字列にして print し、出力ファイルの形でファイルに書いて `maze_analyzer.py` に通せば確認できる。

---

## レビューのルール

- 相手のコードを main に入れる前に、**読んだ人が「この行は何をしているか」を説明できる**ことを条件にする
- 説明できない行があったら、書いた人がその場で説明する。説明できなければ書き直す（AI が書いたものも同じ。subject の AI の章）
- `make lint` がエラー 0 でないものは入れない

---

## 進み具合の記録（README の「計画と変化」用）

| 日付 | 誰 | やったこと | 計画からの変更・気づき |
|---|---|---|---|
| | | | |
