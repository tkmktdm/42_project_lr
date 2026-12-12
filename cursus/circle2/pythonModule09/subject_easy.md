# Module 09 Cosmic Data — 要点だけ版

テーマは **Pydantic（v2）によるデータの検証**。`BaseModel`、`Field` の制約、`@model_validator` による独自ルール、入れ子のモデル。原文は [en.subject.pdf](en.subject.pdf)、全訳は [ja.subject.md](ja.subject.md)。

## 全問共通ルール

- Python 3.10 以上、flake8 が通ること、全コードに型ヒントを付けて mypy で確認すること
- 組み込み関数と標準ライブラリ（`json`、`csv`、`datetime` など）は全部使ってよい
- **仮想環境を使う**。パッケージは **pip** で入れる。全問で **Pydantic 2.x** を使う
- `@validator` は古い（v1 の）書き方なので**使わない**。独自の検証は **`@model_validator(mode='after')`**
- 各課題は `ex0/` `ex1/` `ex2/` に置く。順番に積み上げる
- コメントと分かりやすい変数名で、学んだ過程を残す

```
$> python3 -m venv venv && source venv/bin/activate
(venv) $> pip install "pydantic>=2" flake8 mypy
(venv) $> python3 ex0/space_station.py
```

| 道具 | 役割 |
|---|---|
| `BaseModel` | 継承すると、型ヒントどおりに検証するクラスになる |
| `Field(...)` | 制約（`min_length` / `max_length` / `ge` / `le`）やデフォルト値を付ける |
| `@model_validator(mode='after')` | 項目ごとの検証が終わった後に、モデル全体を見て検証する。最後に `self` を返す |
| `ValidationError` | 検証に失敗したときの例外。`e.errors()` で中身を1件ずつ見られる |

---

## ex0 `ex0/space_station.py` — BaseModel と Field

`SpaceStation` モデル:

| 項目 | 型と制約 |
|---|---|
| `station_id` | 文字列、3〜10 文字 |
| `name` | 文字列、1〜50 文字 |
| `crew_size` | 整数、1〜20 |
| `power_level` / `oxygen_level` | 小数、0.0〜100.0 |
| `last_maintenance` | 日時（datetime） |
| `is_operational` | 真偽値、デフォルト `True` |
| `notes` | 省略できる文字列、200 文字まで |

`main()`: 正しいステーションを作って表示 → 不正なもの（`crew_size` > 20 など）を作ろうとして、エラーメッセージを表示する

```
Space Station Data Validation
========================================
Valid station created:
ID: ISS001
Name: International Space Station
Crew: 6 people
Power: 85.5%
Oxygen: 92.3%
Status: Operational
========================================
Expected validation error:
Input should be less than or equal to 20
```

- **考えておくこと:** 自動の型変換はどう動くか。datetime の項目に文字列の日時を渡すとどうなるか

---

## ex1 `ex1/alien_contact.py` — @model_validator で独自ルール

- `ContactType` 列挙型: `radio`、`visual`、`physical`、`telepathic`
- `AlienContact` モデル: `contact_id`（5〜15 文字）、`timestamp`、`location`（3〜100 文字）、`contact_type`、`signal_strength`（0.0〜10.0）、`duration_minutes`（1〜1440）、`witness_count`（1〜100）、`message_received`（省略可、500 文字まで）、`is_verified`（デフォルト `False`）

`@model_validator(mode='after')` のルール:

1. ID は `"AC"` で始まる
2. physical（物理的接触）は verified でなければならない
3. telepathic（テレパシー）は目撃者 3 人以上
4. 強い信号（> 7.0）にはメッセージが必要

```
Valid contact report:
ID: AC_2024_001
Type: radio
...
Message: 'Greetings from Zeta Reticuli'
======================================
Expected validation error:
Telepathic contact requires at least 3 witnesses
```

---

## ex2 `ex2/space_crew.py` — 入れ子のモデル

- `Rank` 列挙型: `cadet`、`officer`、`lieutenant`、`captain`、`commander`
- `CrewMember`: `member_id`（3〜10 文字）、`name`（2〜50 文字）、`rank`、`age`（18〜80）、`specialization`（3〜30 文字）、`years_experience`（0〜50）、`is_active`（デフォルト `True`）
- `SpaceMission`: `mission_id`（5〜15 文字）、`mission_name`（3〜100 文字）、`destination`（3〜50 文字）、`launch_date`、`duration_days`（1〜3650）、**`crew`（`CrewMember` のリスト、1〜12 人）**、`mission_status`（デフォルト `"planned"`）、`budget_millions`（1.0〜10000.0）

`@model_validator(mode='after')` のルール:

1. ID は `"M"` で始まる
2. Commander か Captain が最低1人いる
3. 長期ミッション（> 365 日）は、乗組員の 50% 以上が経験5年以上
4. 全員がアクティブ

```
Valid mission created:
Mission: Mars Colony Establishment
...
Crew members:
- Sarah Connor (commander) - Mission Command
...
Expected validation error:
Mission must have at least one Commander or Captain
```

- **考えておくこと:** 入れ子のモデルはどう検証されるか。中の `CrewMember` が1人だけ不正だと、どうなるか
