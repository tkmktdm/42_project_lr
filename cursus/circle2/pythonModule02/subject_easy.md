# Module 02 Garden Guardian — 要点だけ版

テーマは**例外処理**（`try` / `except` / `raise` / `finally` / 自作例外）。原文は [en.subject.pdf](en.subject.pdf)、全訳は [ja.subject.md](ja.subject.md)。

## 全問共通ルール

- Python 3.10 以上、flake8 が通ること、全関数に型ヒントを付けて mypy で確認すること
- **絶対に落ちない**こと（例外は必ずどこかで捕まえる）
- `try` / `except` は必須。`raise` などのキーワードや組み込み例外は自由に使ってよい
- 使ってよい関数は問題ごとに決まっている。`range()`、`len()`、`type()` などもリストになければ使えない
- 出力は実行例と**一字一句同じ**にする

---

## ex0 `ex0/ft_first_exception.py`　使えるもの: `int()` `print()`

| 作るもの | やること |
|---|---|
| `input_temperature(temp_str)` | 文字列を `int` にして返すだけ。失敗したときの処理はここでは書かない |
| `test_temperature()` | `"25"` と `"abc"` を渡し、失敗したら捕まえてメッセージを表示する |

**ポイント:** エラーは「起きた場所」ではなく「呼び出した側」で捕まえる。

```
=== Garden Temperature ===
Input data is '25'
Temperature is now 25°C
Input data is 'abc'
Caught input_temperature error: invalid literal for int() with base 10: 'abc'
All tests completed - program didn't crash!
```

---

## ex1 `ex1/ft_raise_exception.py`　使えるもの: `int()` `print()`

ex0 の改良版。

| 作るもの | やること |
|---|---|
| `input_temperature` | 0〜40（**0 と 40 は OK**）の範囲外なら、**自分で例外を投げる** |
| `test_temperature` | `"25"` `"abc"` `"100"` `"-50"` の4つを試す |

**ポイント:** 数値には変換できても値がおかしい場合は、自分で `raise` してエラーにする。

```
=== Garden Temperature Checker ===
Input data is '25'
Temperature is now 25°C
Input data is 'abc'
Caught input_temperature error: invalid literal for int() with base 10: 'abc'
Input data is '100'
Caught input_temperature error: 100°C is too hot for plants (max 40°C)
Input data is '-50'
Caught input_temperature error: -50°C is too cold for plants (min 0°C)
All tests completed - program didn't crash!
```

---

## ex2 `ex2/ft_different_errors.py`　使えるもの: `print()` `open()` `int()`

| 作るもの | やること |
|---|---|
| `garden_operations(n)` | n=0〜3 で**わざと**次の例外を起こす。それ以外の n では何もせず return する |
| `test_error_types()` | 0〜4 を順に試し、例外の種類ごとに別のメッセージを表示する |

| n | 起こす例外 | 例 |
|---|---|---|
| 0 | `ValueError` | `int("abc")` |
| 1 | `ZeroDivisionError` | 0 で割る |
| 2 | `FileNotFoundError` | `/non/existent/file` を open する |
| 3 | `TypeError` | 文字列 + 数値 |

**ポイント:**
- **1つの `try` で複数の種類を捕まえる**書き方を見せる
- `type()` は使えないので、例外の種類名は別の方法で表示し分ける
- n=3 の行で mypy がエラーを出すのは想定どおり。わざと残す

```
=== Garden Error Types Demo ===
Testing operation 0...
Caught ValueError: invalid literal for int() with base 10: 'abc'
Testing operation 1...
Caught ZeroDivisionError: division by zero
Testing operation 2...
Caught FileNotFoundError: [Errno 2] No such file or directory: '/non/existent/file'
Testing operation 3...
Caught TypeError: can only concatenate str (not "int") to str
Testing operation 4...
Operation completed successfully
All error types tested successfully!
```

---

## ex3 `ex3/ft_custom_errors.py`　使えるもの: `print()`

自作の例外クラスを3つ作る。

```
Exception
 └─ GardenError          ガーデン全般のエラー
     ├─ PlantError       植物のエラー
     └─ WaterError       水やりのエラー
```

- メッセージを渡さずに作ったときは、クラスごとの**デフォルトメッセージ**（例: `"Unknown plant error"`）を持つ
- 次の3つを見せる関数を作る
  1. 自作例外を投げる
  2. `PlantError` や `WaterError` を個別に捕まえる
  3. `except GardenError` だけで両方とも捕まえられる

```
=== Custom Garden Errors Demo ===
Testing PlantError...
Caught PlantError: The tomato plant is wilting!
Testing WaterError...
Caught WaterError: Not enough water in the tank!
Testing catching all garden errors...
Caught GardenError: The tomato plant is wilting!
Caught GardenError: Not enough water in the tank!
All custom error types work correctly!
```

---

## ex4 `ex4/ft_finally_block.py`　使えるもの: `print()` `str.capitalize()`

| 作るもの | やること |
|---|---|
| `water_plant(name)` | 名前が「先頭だけ大文字」（`Tomato`）なら OK を表示する。違えば（`lettuce`、`TOMATO`）`PlantError` を投げる |
| `test_watering_system()` | Opening を表示 → 何本か水やり → **エラーが出たらそこで打ち切って main に戻る** → **必ず Closing を表示** |

**ポイント:**
- `try` / `except` / `finally` を使う
- 途中で return しても、`finally` の中の Closing は必ず表示される
- `PlantError` は ex3 から import せず、このファイルにも書く（各課題は独立している）

```
=== Garden Watering System ===
Testing valid plants...
Opening watering system
Watering Tomato: [OK]
Watering Lettuce: [OK]
Watering Carrots: [OK]
Closing watering system
Testing invalid plants...
Opening watering system
Watering Tomato: [OK]
Caught PlantError: Invalid plant name to water: 'lettuce'
.. ending tests and returning to main
Closing watering system
Cleanup always happens, even with errors!
```

---

## 評価で聞かれること（subject に書かれている問い）

- Python に例外の種類がいくつもあるのはなぜか。1つの `try` で複数の種類を捕まえるにはどうするか（ex2）
- 組み込みの例外ではなく自作の例外を作るのはどんなときか。継承は例外の整理にどう役立つか（ex3）
- エラーが起きても後片付けが大事なのはなぜか。`finally` はどう役立つか（ex4）
