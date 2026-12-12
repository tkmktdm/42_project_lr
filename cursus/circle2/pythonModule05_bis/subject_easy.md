# Module 05 bis The Codex — 要点だけ版

テーマは**仮想環境**・**依存関係の管理（pip / Poetry）**・**環境変数（.env）**と、**import のしくみ**（パッケージ、`__init__.py`、絶対 / 相対 import、循環 import）。原文は [en.subject.pdf](en.subject.pdf)、全訳は [ja.subject.md](ja.subject.md)。

## 全問共通ルール

- Python 3.10 以上、flake8 が通ること、全コードに型ヒントを付けて mypy で確認すること
- `eval()` と `exec()` 以外の組み込み関数は全部使ってよい
- import は**課題ごとの使用可能リストを守る**
  - ex0 / ex1: 外部ライブラリ（pandas、numpy、python-dotenv）を入れて使う
  - ex2〜ex4: **自分で作ったモジュールだけ**。関数はシンプルにして、文字列を返すだけにする
- **`sys.path` を変えるのは禁止**
- **仮想環境と `.env` は提出しない**
- ex0 / ex1 はそれぞれのフォルダで完結する。ex2〜ex4 は**リポジトリのルート**で、1つのパッケージ `alchemy/` を育てていく

```
.
|-- ex0/  construct.py  loading.py  pyproject.toml  requirements.txt
|-- ex1/  oracle.py  requirements.txt  .env.example  .gitignore
|-- alchemy/
|   |-- __init__.py  elements.py  potions.py
|   |-- transmutation/  __init__.py  recipes.py
|   `-- grimoire/  __init__.py  light_spellbook.py  light_validator.py
|                               dark_spellbook.py   dark_validator.py
|-- elements.py
|-- ft_alembic_0.py  ft_alembic_1.py
|-- ft_distillation_0.py  ft_transmutation_0.py
`-- ft_kaboom_0.py  ft_kaboom_1.py
```

スクリプトは全部、**42_develop（ルート）で実行する**: `cd 42_develop && python3 ft_alembic_0.py`

---

## ex0 Part 1 `ex0/construct.py` — 仮想環境の中か外かを見分ける

- 仮想環境の**外**: 警告と、venv の作り方・有効にする方法を表示する
- 仮想環境の**中**: 環境の名前・パスと、パッケージが入る場所（site-packages）を表示する
- 外と中で、**パッケージの入る場所が違う**ことを見せる

```
$> python3 ex0/construct.py
LABORATORY STATUS: You are working in the open
Current Python: /usr/bin/python3.11
Virtual Environment: None detected
WARNING: You are in the global environment!
...
$> python3 -m venv lab_env
$> source lab_env/bin/activate
(lab_env) $> python3 ex0/construct.py
LABORATORY STATUS: The laboratory is sealed
Current Python: /path/to/lab_env/bin/python
Virtual Environment: lab_env
Environment Path: /path/to/lab_env
...
Reagent installation path:
/path/to/lab_env/lib/python3.11/site-packages
```

## ex0 Part 2 `ex0/loading.py` — 外部ライブラリを入れてバージョンを出す

- pandas と numpy を **`requirements.txt`（pip 用）と `pyproject.toml`（Poetry 用）の両方**に書く
- それぞれ import して、バージョンを表示する
- **入っていなくても落ちない**。pip と Poetry のインストール方法を表示する
- 出力の中で、pip と Poetry の違いを説明する

```
$> pip install -r ex0/requirements.txt
$> python3 ex0/loading.py
REAGENT STATUS: Loading reagents...
Checking dependencies:
[OK] pandas (2.1.0) - Data manipulation ready
[OK] numpy (1.25.0) - Numerical computation ready
pip vs Poetry:
...
All reagents present and accounted for.
```

- **考えておくこと:** 仮想環境が隔離するもの・しないもの。requirements.txt ではなく Poetry を選ぶのはどんなときか

---

## ex1 `ex1/oracle.py` — 設定を環境変数と .env から読む

- 読む設定: `MATRIX_MODE`（development / production）、`DATABASE_URL`、`API_KEY`、`LOG_LEVEL`、`ZION_ENDPOINT`
- `.env` は **python-dotenv** で読む（自分でパーサを書かない）
- **development と production で出力を変える**（どう変えるかは自由）
- 設定がなくても落ちない。デフォルト値を使い、警告を出す
- **環境変数は .env より優先**する
- `.env` は `ex1/.gitignore` に書く。**理由を説明できるように**

```
$> python3 ex1/oracle.py                         # 設定なし → 警告とデフォルト値
$> cp ex1/.env.example ex1/.env && python3 ex1/oracle.py   # .env から読む
$> MATRIX_MODE=production API_KEY=secret123 python3 ex1/oracle.py   # 環境変数が勝つ
```

- **考えておくこと:** 秘密をコードの定数ではなく環境変数に置くのはなぜか。それでもまだ危ない点は何か

---

## ex2 Alembic — パッケージが外に見せるもの

| ファイル | 中身 |
|---|---|
| `elements.py`（ルート） | `create_fire()`、`create_water()` |
| `alchemy/elements.py` | `create_earth()`、`create_air()` |
| `alchemy/__init__.py` | **`create_air` だけ**を公開する（`create_earth` は公開しない） |

- `ft_alembic_0.py`: `import elements` で fire を作る
- `ft_alembic_1.py`: `import alchemy` で air を作り、次に `alchemy.create_earth()` を呼んで **AttributeError で落ちる**（mypy のエラーも、わざと出ている）
- **考えておくこと:** 何も private にしていないのに earth に届かないのはなぜか。`__init__.py` は何を変えたのか

```
Testing create_air: Air element created
...
AttributeError: module 'alchemy' has no attribute 'create_earth'. Did you mean: 'create_air'?
```

---

## ex3 Distillation / Transmutation — 入れ子の import、絶対と相対

- `alchemy/potions.py`: `healing_potion()`（earth と air）、`strength_potion()`（fire と water）。fire と water は**パッケージの外**にある
- `ft_distillation_0.py`: `from alchemy.potions import ...` で2つを呼ぶ
- `alchemy/transmutation/`（サブパッケージ）の `recipes.py`: `lead_to_gold()`。**絶対 import と相対 import を最低1つずつ**使う
- `ft_transmutation_0.py`: `import alchemy.transmutation.recipes` で呼ぶ

```
Testing lead to gold: Recipe transmuting Lead to Gold: brew 'Air element created' and 'Strength potion brewed with 'Fire element created' and 'Water element created'' mixed with 'Fire element created'
```

- **考えておくこと:** 絶対 import と相対 import は、それぞれどんなときに使うか

---

## ex4 Avoid the Explosion — 循環 import

**光（動く）**

| ファイル | 中身 |
|---|---|
| `light_spellbook.py` | `light_spell_allowed_ingredients()` → `["earth", "air", "fire", "water"]`、`light_spell_record(spell_name, ingredients)` |
| `light_validator.py` | `validate_ingredients(ingredients)` → 材料と `VALID` / `INVALID` を含む文字列。許可された材料が1つでも入っていれば VALID（大文字小文字は区別しない） |

- spellbook は validator を、validator は spellbook を必要とする（**お互いに必要**）。それでも爆発しないように書く
- 方法はいくつかある。**1つ選んで、ほかの方法も評価で説明できるように**しておく

**闇（爆発する）**

- `dark_spellbook.py` / `dark_validator.py`。材料は `"bats"` `"frogs"` `"arsenic"` `"eyeball"`
- **両方のファイルの先頭**で、素朴にお互いを import する → ImportError で壊れたままにする
- 光のコピーで名前だけ変えるのはダメ。**import の書き方だけが違う**ように、わざと書く

```
$> python3 ft_kaboom_0.py
Testing record light spell: Spell recorded: Fantasy (Earth, wind and fire - VALID)
$> python3 ft_kaboom_1.py
...
ImportError: cannot import name 'dark_spell_allowed_ingredients' from partially initialized module 'alchemy.grimoire.dark_spellbook' (most likely due to a circular import)
```

- **考えておくこと:** どちらも「お互いを必要とする2つのファイル」なのに、なぜ片方だけが爆発するのか

---

## 評価で聞かれること

- 新しい仮想環境を、一から作ってみせる
- import のしくみを、どれでも説明する
- パッケージが公開するもの（`__init__.py`）を、その場で変える
- 循環依存を壊して、また直す
