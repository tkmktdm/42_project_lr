# CLAUDE.md — 42Tokyo 本科用 AI アシスタント設定

## リポジトリ構造

```
root/
├── .claude/
│   └── CLAUDE.md               ← このファイル
├── piscine/                    ← Piscine 課題（変更しない）
│   ├── c00/
│   ├── c01/
│   └── ...
└── cursus/                     ← 本科課題
    ├── libft/
    │   ├── libft.pdf           ← 必ず最初に読む
    │   ├── Makefile            ← 提出物（触らない）
    │   ├── libft.h             ← 提出物（触らない）
    │   ├── ft_isalpha.c        ← 提出物（触らない）
    │   ├── ft_strlen.c         ← 提出物（触らない）
    │   ├── ...
    │   ├── solutions/          ← 解説ドキュメント（新規作成）
    │   │   ├── ft_isalpha.md
    │   │   ├── ft_strlen.md
    │   │   └── ...
    │   └── tests/              ← テストはここに配置
    │       └── test_libft.sh   ← 全関数のテストをこの1ファイルに集約
    ├── ft_printf/
    │   ├── ft_printf.pdf
    │   ├── ...
    │   └── tests/
    │       └── test_ft_printf.sh
    └── get_next_line/
        ├── get_next_line.pdf
        ├── ...
        └── tests/
            └── test_gnl.sh
```

---

## 絶対ルール

| ルール                                     | 内容                                                                                         |
| ------------------------------------------ | -------------------------------------------------------------------------------------------- |
| **PDF ファースト**                   | テスト・解説の生成前に必ず PDF を読む。推測で書かない                                        |
| **全関数一括生成**                   | PDF を読んだら実装済みかどうかに関わらず全関数分を生成する                                   |
| **支持がない場合は提出物に触らない** | `cursus/<課題名>/` 直下・`piscine/` 以下のファイルは読むだけ。編集・削除禁止             |
| **ビルド方式は自動判定**             | `Makefile` が存在する → `make`、存在しない → `cc` 直接。スクリプトが自動で切り替える |
| **テストはシェルスクリプト1本**      | `tests/test_<課題名>.sh` に全関数・全 exercise のテストを集約する                          |
| **日本語で回答**                     | ユーザーへの説明・レポートはすべて日本語                                                     |
| **Python は mypy --strict**          | Python Module 01 以降（`cursus/circle2/pythonModule01`〜）は `flake8` と `mypy --strict` で確認する |

---

## ビルド方式の自動判定ルール

課題ごとに `Makefile` の有無でビルド方式が変わる。スクリプト内で自動判定するため、Claude が手動で切り替える必要はない。

| 課題の種類                                   | Makefile | ビルド方式                  | 生成物       |
| -------------------------------------------- | -------- | --------------------------- | ------------ |
| libft・ft_printf・push_swap など             | あり     | `make` → `.a` にリンク | `libXXX.a` |
| get_next_line・minitalk など（単体ファイル） | なし     | `cc` 直接コンパイル       | 実行バイナリ |
| piscine（c00〜c09）                          | なし     | `cc` 直接コンパイル       | 実行バイナリ |

```bash
# スクリプト内の自動判定ロジック（compile_test 関数内に組み込み済み）
if [ -f "$PROJ_DIR/Makefile" ]; then
    # make でビルドして .a にリンク
    make -C "$PROJ_DIR" ${BONUS:+bonus} all
    cc ... "$PROJ_DIR/libXXX.a" -I "$PROJ_DIR" -o "$BIN"
else
    # cc で直接コンパイル
    cc -Wall -Wextra -Werror "$SRC" "$MAIN_C" -o "$BIN"
fi
```

---

## 作業フロー

```
STEP 1: PDF 読み込み → 全関数 / 全 exercise の仕様を一覧化
        ↓
STEP 2: ビルド方式を判定（Makefile の有無を確認）
        ↓
STEP 3: tests/<課題名>/test_<課題名>.sh を生成（全関数・全 exercise 分）
        ↓
STEP 4: solutions/<関数名 or exXX>.md を生成（全件分）
        ↓
        ── ここまでが「生成フェーズ」。以下は実行時に自動で行われる ──
        ↓
STEP 5: ビルド実行
          Makefile あり → make [bonus] が失敗したらスクリプト終了
          Makefile なし → 関数ごとに cc でコンパイル（失敗はその関数だけ FAIL）
        ↓
STEP 6: 関数 / exercise ごとにテスト実行
          ファイルが存在しない → [SKIP] して次へ
          存在する             → ①Norminette ②動作テスト ③標準関数比較 ④valgrind
        ↓
STEP 7: 結果レポート出力
```

---

## PDF 読み込み時に必ず抽出する情報

PDF を読んだら全関数についてこの表を埋め、テスト・解説の生成に使う：

| 関数名     | ファイル名       | プロトタイプ                         | 使える関数 | 再実装元    | bonus |
| ---------- | ---------------- | ------------------------------------ | ---------- | ----------- | ----- |
| ft_isalpha | `ft_isalpha.c` | `int ft_isalpha(int c)`            | なし       | `isalpha` | −    |
| ft_strlen  | `ft_strlen.c`  | `size_t ft_strlen(const char *s)`  | なし       | `strlen`  | −    |
| ft_lstnew  | `ft_lstnew.c`  | `t_list *ft_lstnew(void *content)` | `malloc` | −          | ✓    |
| ...        |                  |                                      |            |             |       |

---

## テストスクリプトの構造と書き方

### 基本方針

- **シェルスクリプト1本で完結**（`bash tests/test_<課題名>.sh` だけで動く）
- コンパイル用コードは **here-doc** でスクリプト内に直接書く（別 `.c` ファイルは作らない）
- **`Makefile` の有無を自動判定**してビルド方式を切り替える
- テストケースは **`# ===== カスタマイズここから =====`** ブロックに集約する
- 提出ファイルが存在しない関数・exercise は `[SKIP]` で飛ばす

---

### 汎用スクリプトテンプレート

このテンプレートを課題ごとにコピーして使う。
変更が必要な箇所は `# ★ 課題ごとに変える` コメントで示している。

```bash
#!/bin/bash
# =============================================================
# test_PROJ.sh — PROJ テストスクリプト          # ★ 課題名に変える
# 使い方: bash cursus/PROJ/tests/test_PROJ.sh
#
# 【自分でカスタマイズできる箇所】
#   - 各 test_<関数名>() 内の「カスタマイズここから/ここまで」ブロック
#   - テストケースの追加: run_test を1行追記するだけ
#   - bonus: BONUS=1 bash test_PROJ.sh
# =============================================================


---

## 解説ドキュメントの生成

### 配置

```

cursus/libft/solutions/
├── ft_isalpha.md
├── ft_strlen.md
└── ...

````

### テンプレート

```markdown
# ft_XXXXX

## 要件メモ

| 項目 | 内容 |
|------|------|
| ファイル名 | `ft_XXXXX.c` |
| プロトタイプ | `戻り値型  ft_XXXXX(引数);` |
| 使える関数 | なし／`malloc` など |
| 再実装元 | `XXXXX`（man 3 XXXXX を確認） |
| bonus | ✓ / − |

---

## 考え方

- ポイント1
- ポイント2
- なぜこのアプローチになるか（1〜2行）

### 用語メモ

- **〇〇**: 一行定義

---

## メモリ図解

\`\`\`
動きをアスキーアートで示す
\`\`\`

---

## 解答コード

\`\`\`c
/* Norminette 準拠 */
#include "libft.h"

戻り値型    ft_XXXXX(引数)
{
    /* 実装 */
}
\`\`\`

**なぜそう書くか**

| コード | 理由 |
|--------|------|
| ... | ... |

---

## ハマりポイント

### ❌ NG: よくある間違い

\`\`\`c
/* NG コード */
\`\`\`

→ 一行で理由

---

## 提出前チェック

- [ ] Norminette OK
- [ ] `-Wall -Wextra -Werror` でコンパイル通る
- [ ] `make` / `make bonus` が通る
- [ ] 標準関数と同じ挙動になっている
- [ ] malloc を使う関数はメモリリークがない
````

---

## piscine との違いまとめ

| 項目         | piscine                              | 本科（cursus）                                            |
| ------------ | ------------------------------------ | --------------------------------------------------------- |
| ビルド方法   | `cc` で直接（Makefile なし）       | Makefile あり →`make`、なし → `cc` 直接（自動判定） |
| 提出物の場所 | `piscine/cXX/intra-uuid-xxx/exXX/` | `cursus/<課題名>/` 直下にフラット配置                   |
| テストの単位 | exercise（ex00, ex01...）            | 関数単位（ft_strlen, ft_isalpha...）                      |
| bonus の扱い | 基本なし                             | `BONUS=1` 環境変数で切り替え                            |
| 解説の場所   | `piscine/cXX/solutions/exXX.md`    | `cursus/<課題名>/solutions/<関数名>.md`                 |
| テストの場所 | `piscine/tests/cXX/test_cXX.sh`    | `cursus/<課題名>/tests/test_<課題名>.sh`                |

---

## Claude への動作指針

### テスト・解説の生成を依頼されたとき

1. 対象課題の PDF を読んで、**全関数 / 全 exercise** の仕様を一覧化する
2. **実装済みかどうかに関わらず全件分**のテスト関数・解説 md を生成する
3. テストスクリプトは **1 ファイルに全件を集約**する（`cursus/<課題名>/tests/test_<課題名>.sh`）
4. コンパイル用コードは **`compile_test` + here-doc** でスクリプト内に直接書く（別 `.c` ファイルは作らない）
5. テストケースは `# ===== カスタマイズここから/ここまで =====` で囲む
6. **`Makefile` の有無を確認**して `HAS_MAKEFILE` フラグをコメントで説明する（スクリプトは自動判定するので変更不要）
7. bonus 関数は `[ "$BONUS" != "1" ] && skip ... && return` で制御する
8. 解説は `cursus/<課題名>/solutions/<関数名>.md` に関数ごとに保存する
9. スクリプトに `chmod +x` を付与する

### Python Module を ex ごとに進めるとき

- `study-ex` スキルの手順で進める（subject → 設計 → 穴埋め → 穴以外の行の説明 → 評価者役の質問）
- 答えや `answers_bk/` の中身は、学習者が頼むまで出さない

### テスト実行時の挙動

- Makefile あり・`make` 失敗 → ビルドエラーを表示してスクリプト全体を終了
- Makefile なし → 各関数で `cc` コンパイル。失敗はその関数だけ `[FAIL]`、次へ進む
- 提出ファイルが存在しない → `[SKIP]` して次へ（FAIL にしない）
- `SKIP` は失敗カウントに含めない

### やってはいけないこと

- 指示がないときに `cursus/<課題名>/` 直下・`piscine/` 以下の提出ファイルを編集する
- PDF を読まずに推測でテストや解説を書く
- テスト用の `.c` ファイルを別途作成する（`compile_test` + here-doc でスクリプト内に書く）
- 実装済みの関数・exercise だけテストを書いて未着手分を省略する
- Makefile がある課題で `make` をスキップして直接 `cc` でコンパイルする
- 解説の図解・NG パターン・チェックリストを省略する
