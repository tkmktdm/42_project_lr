# The Codex

**Python の import の謎を極める**

> **概要:** 錬金術の実験を通して、Python の import という古代の技を見つけ出す。4つの神聖な謎、つまりパッケージの初期化、import の経路、絶対参照と相対参照、循環依存の解消を身につける。
>
> **バージョン:** 2.0

原文: [en.subject.pdf](en.subject.pdf)。実行例の入出力、クラス名、関数名、ファイル名、指定の文字列は原文のまま記載している。解釈に迷う場合は原文を優先すること。

> **注意:** 同じ「The Codex」の名前で、内容を拡張した新版 [pythonModule05_bis](../../pythonModule05_bis/ja.subject.md) がある（この import の課題に、旧 Module 08 の仮想環境・環境変数の内容を加えたもの）。

## 目次

- [第 I 章 AI に関する指示](#第-i-章-ai-に関する指示)
- [第 II 章 はじめに](#第-ii-章-はじめに)
- [第 III 章 全般的な指示](#第-iii-章-全般的な指示)
- [第 IV 章 必須パート](#第-iv-章-必須パート)
  - [IV.1 Part I: The Alembic](#iv1-part-i-the-alembic)
  - [IV.2 Part II: Distillation](#iv2-part-ii-distillation)
  - [IV.3 Part III: The Great Transmutation](#iv3-part-iii-the-great-transmutation)
  - [IV.4 Part IV: Avoid the Explosion](#iv4-part-iv-avoid-the-explosion)
- [第 V 章 提出方法](#第-v-章-提出方法)

---

## 第 I 章 AI に関する指示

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

## 第 II 章 はじめに

**錬金術師の実験室へようこそ、若き見習いよ！**

中世、錬金術師たちは卑金属を金に変えようとした。今日、Python の錬金術師であるあなたは、散らばったコードを整理された再利用可能な魔法の公式へ変える方法を学ぶ。古代の錬金術師が章と節で整理された魔導書（グリモワール）を持っていたように、Python のコードもモジュールとパッケージに整理しなければならない。

だが気をつけよ！ 錬金術師の道は謎に満ちている。

- `__init__.py` を使う。単なるフォルダを魔法のパッケージへ変える入り口である
- 遠く離れたモジュールから、遠く離れたモジュールのコードを呼び出す
- 絶対 import と相対 import を使い分ける
- 循環依存を避ける

このコーデックスでは、自分だけの錬金術の実験室、つまりこの4つの神聖な謎を示す完全な Python パッケージを作る。

> import をただ動かすのではなく、import がどう動くのかを理解することに集中すること。真の錬金術師は、変成の過程の一歩一歩を理解しているものである！

---

## 第 III 章 全般的な指示

- プロジェクトは **Python 3.10 以降**で書くこと。
- プロジェクトは **flake8** のコーディング規約に従うこと。
- すべてのコードに網羅的な型アノテーションを付けること。**mypy** で確認すること。
- すべての標準クラスとコレクション、およびそのメソッドを使用できる（`int`、`str`、`list`、`dict` など）。
- `eval()` と `exec()` を除くすべての組み込み関数を使用できる。
- このプロジェクトで自分が作るモジュールとファイルの import のみ許可される。
- `sys.path` を変更することは禁止である。

このプロジェクトは4つのパートに分かれており、それらで1つのファイルとフォルダの構造を作り上げる。プロジェクトの最後には、ツリーは次のようになっているはずである。

```
.
|-- alchemy
|   |-- __init__.py
|   |-- elements.py
|   |-- grimoire
|   |   |-- __init__.py
|   |   |-- dark_spellbook.py
|   |   |-- dark_validator.py
|   |   |-- light_spellbook.py
|   |   `-- light_validator.py
|   |-- potions.py
|   `-- transmutation
|       |-- __init__.py
|       `-- recipes.py
|-- elements.py
|-- ft_alembic_0.py
|-- ft_alembic_1.py
|-- ft_alembic_2.py
|-- ft_alembic_3.py
|-- ft_alembic_4.py
|-- ft_alembic_5.py
|-- ft_distillation_0.py
|-- ft_distillation_1.py
|-- ft_kaboom_0.py
|-- ft_kaboom_1.py
|-- ft_transmutation_0.py
|-- ft_transmutation_1.py
`-- ft_transmutation_2.py
```

> すべての関数はシンプルにし、文字列を返すようにすること。複雑なロジックではなく、import の概念に集中すること。

---

## 第 IV 章 必須パート

### IV.1 Part I: The Alembic

どんな錬金術師も、蒸留器（アランビック）に入れるシンプルな材料から始める！ ただし、材料には近くにあるものもあれば、そうでないものもある。この最初のパートでは、import の仕組みを使ってローカルのファイルとモジュールにアクセスする。

まず、実験室のアーキテクチャの部品を作る（その後でテスト一式を作る）。

`elements.py` には次のものを含める。

- 文字列 "Fire element created" を返すだけの関数 `create_fire()`。
- 文字列 "Water element created" を返すだけの関数 `create_water()`。

`alchemy/elements.py` には次のものを含める。

- 文字列 "Earth element created" を返すだけの関数 `create_earth()`。
- 文字列 "Air element created" を返すだけの関数 `create_air()`。

`alchemy/__init__.py` には次のものを含める。

- `alchemy` モジュールを部分的に import するのに役立つもの。`ft_alembic_4.py` を参照。

実験室のアーキテクチャを入念にテストするため、次の6つのスクリプトを作ること。

- `ft_alembic_0.py` は `import ...` の構文で `elements.py` に直接アクセスし、fire を作る。
- `ft_alembic_1.py` は `from ... import ...` の構文で `elements.py` に直接アクセスし、water を作る。
- `ft_alembic_2.py` は `import ...` の構文で `alchemy/elements.py` に直接アクセスし、earth を作る。
- `ft_alembic_3.py` は `from ... import ...` の構文で `alchemy/elements.py` に直接アクセスし、air を作る。
- `ft_alembic_4.py` は `import alchemy` で `alchemy` モジュールにアクセスし、air を作る。`create_earth()` 関数はモジュールのインターフェースから公開されず、呼び出すと例外が送出される（例外を捕捉してもしなくてもよい。これは学習目的のためだけである）。mypy のエラーも出るが、これも意図的である。
- `ft_alembic_5.py` は `from alchemy import ...` の構文で `alchemy` モジュールにアクセスし、air を作る。

> `__init__.py` ファイルで flake8 / mypy のエラーに出会うかもしれない。その場合は一般的な慣習に従うこと。

**実行例:**

```
$> python3 ft_alembic_0.py
=== Alembic 0 ===
Using: 'import ...' structure to access elements.py
Testing create_fire: Fire element created
$> python3 ft_alembic_1.py
=== Alembic 1 ===
Using: 'from ... import ...' structure to access elements.py
Testing create_water: Water element created
$> python3 ft_alembic_2.py
=== Alembic 2 ===
Accessing alchemy/elements.py using 'import ...' structure
Testing create_earth: Earth element created
$> python3 ft_alembic_3.py
=== Alembic 3 ===
Accessing alchemy/elements.py using 'from ... import ...' structure
Testing create_air: Air element created
$> python3 ft_alembic_4.py
=== Alembic 4 ===
Accessing the alchemy module using 'import alchemy'
Testing create_air: Air element created
Now show that not all functions can be reached
This will raise an exception!
Testing the hidden create_earth: Traceback (most recent call last):
  File "/tmp/Python/module-06/ft_alembic_4.py", line 12, in <module>
    print(f"{alchemy.create_earth()}")
             ^^^^^^^^^^^^^^^^^^^^
AttributeError: module 'alchemy' has no attribute 'create_earth'. Did you mean: 'create_air'?
$> python3 ft_alembic_5.py
=== Alembic 5 ===
Accessing the alchemy module using 'from alchemy import ...'
Testing create_air: Air element created
```

### IV.2 Part II: Distillation

入れ子の import の技を身につけ、遠く離れたファイルから遠く離れたコードを呼び出そう。

実験室のアーキテクチャを改良し、新しい部品を追加する。

`alchemy/potions.py` には次のものを含める。

- 文字列 "Healing potion brewed with '[作った earth 元素]' and '[作った air 元素]'" を返す関数 `healing_potion()`。
- 文字列 "Strength potion brewed with '[作った fire 元素]' and '[作った water 元素]'" を返す関数 `strength_potion()`。
- 4つの基本元素にアクセスするのに役立つその他のもの。

これらの新機能を確認するため、次の2つのスクリプトを作ること。

- `ft_distillation_0.py` は `from ... import ...` の構文で `alchemy/potions.py` に直接アクセスし、healing と strength の両方のポーションを調合する。
- `ft_distillation_1.py` は `import alchemy` の構文で `alchemy` モジュールにアクセスし、元の strength ポーションと、healing ポーションのパッケージエイリアスである特別な `heal()` ポーションを調合する。`__init__.py` を改良する必要がある。

**実行例:**

```
$> python3 ft_distillation_0.py
=== Distillation 0 ===
Direct access to alchemy/potions.py
Testing strength_potion: Strength potion brewed with 'Fire element created' and 'Water element created'
Testing healing_potion: Healing potion brewed with 'Earth element created' and 'Air element created'
$> python3 ft_distillation_1.py
=== Distillation 1 ===
Using: 'import alchemy' structure to access potions
Testing strength_potion: Strength potion brewed with 'Fire element created' and 'Water element created'
Testing heal alias: Healing potion brewed with 'Earth element created' and 'Air element created'
```

### IV.3 Part III: The Great Transmutation

絶対 import と相対 import をめぐる古代からの論争を理解しよう。同じ魔法の公式へたどり着く2つの異なる道である。

もう一度実験室のアーキテクチャを改良し、新しい部品を追加する。

`alchemy/transmutation/recipes.py` には次のものを含める。

- 文字列 "Recipe transmuting Lead to Gold: brew '[作った air]' and '[作った strength ポーション]' mixed with '[作った fire]'" を返す関数 `lead_to_gold()`。
- 少なくとも1つの絶対 import と1つの相対 import。

すべてが正しく import されることを確認するため、3つのテストスクリプトを作ること。

- `ft_transmutation_0.py` は `import ...` の構文で `alchemy/transmutation/recipes.py` に直接アクセスし、鉛を金に変える。
- `ft_transmutation_1.py` は `import ...` の構文で `transmutation` モジュールを直接 import し、鉛を金に変える。
- `ft_transmutation_2.py` は `import ...` の構文で `alchemy` モジュールを直接 import し、鉛を金に変える。

これらのスクリプトを完成させるために、いくつかのファイルを追加で作成、更新する必要があるかもしれない。

**実行例:**

```
$> python3 ft_transmutation_0.py
=== Transmutation 0 ===
Using file alchemy/transmutation/recipes.py directly
Testing lead to gold: Recipe transmuting Lead to Gold: brew 'Air element created' and 'Strength potion brewed with 'Fire element created' and 'Water element created'' mixed with 'Fire element created'
$> python3 ft_transmutation_1.py
=== Transmutation 1 ===
Import transmutation module directly
Testing lead to gold: Recipe transmuting Lead to Gold: brew 'Air element created' and 'Strength potion brewed with 'Fire element created' and 'Water element created'' mixed with 'Fire element created'
$> python3 ft_transmutation_2.py
=== Transmutation 2 ===
Import alchemy module only
Testing lead to gold: Recipe transmuting Lead to Gold: brew 'Air element created' and 'Strength potion brewed with 'Fire element created' and 'Water element created'' mixed with 'Fire element created'
```

> 錬金術師は、絶対的な経路と相対的な経路をそれぞれどんなときに使うべきだろうか。

### IV.4 Part IV: Avoid the Explosion

モジュール同士が終わりのないループで互いを呼び出そうとすると起きる、爆発的な**循環依存**の呪いを見抜き、断ち切る方法を学ぶ。放っておけば実験室が吹き飛んでしまう！

最後に、実験室のアーキテクチャにこれらの部品を追加する。

`alchemy/grimoire/light_spellbook.py` には次のものを含める。

- 光の魔法で使える材料のリストを返す関数 `light_spell_allowed_ingredients()`。たとえば "earth"、"air"、"fire"、"water" としよう。
- 呪文が記録されたか却下されたかを示す文字列を返す関数 `light_spell_record(spell_name: str, ingredients: str)`。判定は下で説明する検証関数による。

`alchemy/grimoire/light_validator.py` には次のものを含める。

- 材料と "VALID" または "INVALID" のキーワードを含む文字列を返す関数 `validate_ingredients(ingredients: str)`。呪文書の使用可能な材料を少なくとも1つ含んでいれば（大文字小文字は区別しない）、材料は有効である。

次に、両方のファイルを複製して `dark_spellbook.py` と `dark_validator.py` を作り、関数名も変えること。闇の魔法では次の材料を使うことにしよう: "bats"、"frogs"、"arsenic"、"eyeball"。

いくつか呪文を試す時間だ！ 光の魔法は循環依存と実験室の爆発を避けられること、闇の魔法は危険で循環依存のために爆発することを示す2つのスクリプトを作ること。

- `ft_kaboom_0.py` は `grimoire` モジュールに直接アクセスし、光の呪文を問題なく記録する。循環依存を避ける方法は複数ある。どれか1つを選ぶこと。評価でさまざまなアプローチを説明できるよう準備しておくこと。
- `ft_kaboom_1.py` はこっそり `dark_spellbook.py` に直接アクセスし、闇の呪文を記録しようとする。これは失敗して例外を送出しなければならない（捕捉してもしなくてもよい。学習目的のためだけである）。錬金術の実験室が爆発したことを示す。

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
  File "/tmp/Python/module-06/ft_kaboom_1.py", line 7, in <module>
    from alchemy.grimoire.dark_spellbook import dark_spell_record
  File "/tmp/Python/module-06/alchemy/grimoire/dark_spellbook.py", line 2, in <module>
    from .dark_validator import validate_ingredients
  File "/tmp/Python/module-06/alchemy/grimoire/dark_validator.py", line 2, in <module>
    from .dark_spellbook import dark_spell_allowed_ingredients
ImportError: cannot import name 'dark_spell_allowed_ingredients' from partially initialized module 'alchemy.grimoire.dark_spellbook' (most likely due to a circular import) (/tmp/Python/module-06/alchemy/grimoire/dark_spellbook.py)
```

---

## 第 V 章 提出方法

通常どおり、課題を自分の Git リポジトリに提出すること。ディフェンス（評価）では、リポジトリ内の成果物のみが評価される。

期待されるファイルツリーを Git リポジトリのルートに置くこと。

> 評価では、import の仕組みの説明、さまざまな import スタイルの実演、錬金術の実験室の変更を求められることがある。4つの神聖な謎を、実装だけでなく理解しておくこと。
