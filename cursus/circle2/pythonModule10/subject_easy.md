# Module 10 FuncMage — 要点だけ版

テーマは**関数型プログラミング**。lambda、高階関数、クロージャ（`nonlocal`）、`functools`（reduce / partial / lru_cache / singledispatch）、デコレータと `@staticmethod`。原文は [en.subject.pdf](en.subject.pdf)、全訳は [ja.subject.md](ja.subject.md)。

## 全問共通ルール

- Python 3.10 以上、flake8 が通ること、全関数の引数と戻り値に型ヒントを付けること
- import してよいもの: `typing`、`itertools`、`collections.abc`（`Callable` はここから）、課題に必要な標準ライブラリ。`functools` と `operator` は**使ってよい課題だけ**
- **禁止**: 外部ライブラリ、ファイルの読み書き、`eval()` / `exec()`、**グローバル変数**
- 例外処理で、データストリームが壊れないように守る
- 作り込みすぎない。関数型のパターンが分かることに集中する

| ex | ファイル | テーマ | 使用可能 |
|---|---|---|---|
| 0 | `ex0/lambda_spells.py` | lambda | `map` `filter` `sorted` `min` `max` `round` `sum` `len` |
| 1 | `ex1/higher_magic.py` | 高階関数 | `callable()` `Callable` |
| 2 | `ex2/scope_mysteries.py` | クロージャ | `nonlocal` |
| 3 | `ex3/functools_artifacts.py` | functools | `functools` `operator` |
| 4 | `ex4/decorator_mastery.py` | デコレータ | `functools.wraps` `staticmethod`（`time.sleep` も可） |

---

## ex0 `ex0/lambda_spells.py` — lambda で変換する

**変換は全部 lambda で書く**（その場限りの小さい処理に `def` を使わない）

| 関数 | やること |
|---|---|
| `artifact_sorter(artifacts)` | `sorted()` + lambda で、`power` の**降順**に並べる |
| `power_filter(mages, min_power)` | `filter()` + lambda で、`power >= min_power` の魔導士だけ残す |
| `spell_transformer(spells)` | `map()` + lambda で、前後に `"* "` と `" *"` を付ける |
| `mage_stats(mages)` | `max()` / `min()` + lambda で最大・最小、平均は小数第2位まで。`{'max_power', 'min_power', 'avg_power'}` の辞書を返す |

```
Testing artifact sorter...
Fire Staff (92 power) comes before Crystal Orb (85 power)
Testing spell transformer...
* fireball * * heal * * shield *
```

- **考えておくこと:** lambda と普通の関数（`def`）は、それぞれどんなときに使うか

---

## ex1 `ex1/higher_magic.py` — 関数を受け取って関数を返す

呪文は全部同じ形: `def spell(target: str, power: int) -> str`

| 関数 | 返す関数がすること |
|---|---|
| `spell_combiner(spell1, spell2)` | 同じ引数で2つとも唱え、結果を**タプル**で返す |
| `power_amplifier(base_spell, multiplier)` | power を multiplier 倍にしてから唱える |
| `conditional_caster(condition, spell)` | 条件が True のときだけ唱える。ダメなら `"Spell fizzled"` |
| `spell_sequence(spells)` | 全部を順番に唱え、結果を**リスト**で返す |

```
Testing spell combiner...
Combined spell result: Fireball hits Dragon, Heals Dragon
Testing power amplifier...
Original: 10, Amplified: 30
```

- 4つ全部の使い方を、プログラムの中で見せる
- **考えておくこと:** 関数が「第一級市民」とはどういうことか。`Callable` はどのパッケージのものを使うか。`callable()` は何のためにあるか

---

## ex2 `ex2/scope_mysteries.py` — クロージャで状態を覚える

| 関数 | 返すもの |
|---|---|
| `mage_counter()` | 呼ぶたびに 1, 2, 3… と回数を返す関数。**2つ作ったら、それぞれ別に数える** |
| `spell_accumulator(initial_power)` | 渡された量を足して、新しい合計を返す関数 |
| `enchantment_factory(enchantment_type)` | アイテム名を受け取って `"Flaming Sword"` の形で返す関数 |
| `memory_vault()` | `'store'`（保存）と `'recall'`（取り出し。なければ `"Memory not found"`）の関数を入れた辞書 |

- 状態は**グローバル変数ではなく、クロージャで**持つ。書き換えるには `nonlocal`

```
counter_a call 1: 1
counter_a call 2: 2
counter_b call 1: 1
Base 100, add 20: 120
Base 100, add 30: 150
Flaming Sword
Recall 'unknown': Memory not found
```

- **考えておくこと:** `global` が禁止で `nonlocal` が許可されているのはなぜか。2つの違いは何か

---

## ex3 `ex3/functools_artifacts.py` — functools の道具

| 関数 | 使う道具 | やること |
|---|---|---|
| `spell_reducer(spells, operation)` | `functools.reduce` + `operator` | `"add"` `"multiply"` `"max"` `"min"` で畳み込む。空なら 0。知らない操作はエラーを処理する |
| `partial_enchanter(base_enchantment)` | `functools.partial` | `(power, element, target)` の関数から、**power=50 と element を埋めた**3種類を作って辞書で返す |
| `memoized_fibonacci(n)` | `functools.lru_cache` | n 番目のフィボナッチ数。`cache_info()` でキャッシュが効いているか確認できる |
| `spell_dispatcher()` | `functools.singledispatch` | 引数の型で振る舞いを変える関数を返す。`int` → ダメージ、`str` → 付与魔法、`list` → 複数詠唱、それ以外 → 未知 |

```
Sum: 100
Product: 240000
Max: 40
Fib(10): 55
Fib(15): 610
Damage spell: 42 damage
Enchantment: fireball
Multi-cast: 3 spells
Unknown spell type
```

---

## ex4 `ex4/decorator_mastery.py` — デコレータと staticmethod

| 作るもの | やること |
|---|---|
| `spell_timer(func)` | 実行前に `Casting 関数名...`、実行後に `Spell completed in X.XXX seconds`（小数3桁）。結果はそのまま返す |
| `power_validator(min_power)` | **引数付き**デコレータ。power が足りなければ `"Insufficient power for this spell"` を返す |
| `retry_spell(max_attempts)` | 例外が出たら再試行し、`Spell failed, retrying... (attempt n/max)` を表示。全部失敗したら `"Spell casting failed after max attempts"` |
| `MageGuild.validate_mage_name(name)` | `@staticmethod`。3文字以上で、英字とスペースだけなら True |
| `MageGuild.cast_spell(self, spell_name, power)` | `@power_validator(min_power=10)` を付ける。成功なら `"Successfully cast 名前 with power power"` |

- デコレータでは **`functools.wraps`** を使って、元の関数の名前などを残す

```
Casting fireball...
Spell completed in 0.101 seconds
Result: Fireball cast!
Spell failed, retrying... (attempt 1/3)
Spell failed, retrying... (attempt 2/3)
Spell casting failed after 3 attempts
True
False
Successfully cast Lightning with 15 power
Insufficient power for this spell
```

- **考えておくこと:** デコレータで「関心の分離」ができるのはなぜか。`@staticmethod` と普通のメソッドの違いは何か

---

## 評価で聞かれること

- 関数型プログラミングの考え方の説明
- クロージャが状態を覚えている様子の実演
- デコレータが関数をどう変えるかを見せる
