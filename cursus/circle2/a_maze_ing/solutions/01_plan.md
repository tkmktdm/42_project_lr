# A-Maze-ing 進め方

対象の subject: `en.subject.pdf`（Version 2.3）。`~/Downloads/A-Maze-ing.pdf` は古い v2.2 なので使わない。

---

## 1. 何を作るか（1枚で）

```
config.txt ──▶ [設定の読み込み・検証] ──▶ [MazeGenerator] ──▶ [出力ファイル書き出し]
                                              │
                                              └──▶ [ターミナル表示 + メニュー]
                                                     1. 作り直す
                                                     2. 最短経路の表示/非表示
                                                     3. 壁の色を変える
                                                     4. 終了
```

| 提出物 | 場所 | 中身 |
|---|---|---|
| `a_maze_ing.py` | ルート | メインプログラム。`python3 a_maze_ing.py config.txt` で動く |
| `config.txt` | ルート | デフォルトの設定ファイル（必須） |
| `mazegen/` | ルート | 再利用できる迷路生成パッケージ（`MazeGenerator` クラス） |
| `mazegen-1.0.0-py3-none-any.whl` | ルート | ビルド済みパッケージ（`.tar.gz` でも可） |
| `pyproject.toml` | ルート | パッケージのビルドに必要な設定 |
| `Makefile` | ルート | `install` `run` `debug` `clean` `lint`（`lint-strict` は任意） |
| `README.md` | ルート | 1行目は斜体の定型文。必要なセクションは後述 |
| `LICENSE.md` | ルート | 再利用と再配布を許可するライセンス（MIT など） |
| `.gitignore` | ルート | `__pycache__/` `.venv/` `build/` `*.egg-info/` など |

## 2. ディレクトリ構成（案）

```
a_maze_ing/                 ← 提出リポジトリのルート
├── a_maze_ing.py           ← エントリーポイント（引数チェック → 各部品を呼ぶだけ）
├── config.txt
├── app/                    ← 再利用しない側（この課題専用）
│   ├── __init__.py
│   ├── config.py           ← 設定の読み込みと検証
│   ├── output.py           ← 出力ファイルの書き出し
│   └── render.py           ← ターミナル表示とメニュー
├── mazegen/                ← 再利用する側（pip でインストールされる）
│   ├── __init__.py
│   ├── generator.py        ← MazeGenerator
│   └── py.typed            ← 型情報を公開する印（空ファイル）
├── tests/                  ← 提出も採点もされない。pytest で使う
├── pyproject.toml
├── Makefile
├── README.md
├── LICENSE.md
├── .gitignore
└── mazegen-1.0.0-py3-none-any.whl
```

`app/` と `mazegen/` を分けるのがこの課題の肝。`mazegen/` は `app/` を import しない（逆は OK）。こうしておくと、後の課題で `pip install mazegen-*.whl` だけで生成部分を使い回せる。

## 3. 進め方（フェーズ）

締め切りは未定なので日付ではなくフェーズで書く。

### フェーズ 0：2人で決める（半日）

ここを飛ばすと、後で結合するときに必ず揉める。

- [ ] subject を2人で読み合わせる（`ja.subject.md` でよい。迷ったら PDF）
- [ ] `03_roles.md` の「インターフェース」を2人で確定する（クラス名・メソッド名・座標の順番）
- [ ] リポジトリを作り、上の構成で空ファイルを置く
- [ ] `Makefile` の `lint` と `.gitignore` を最初に作る（後から入れると直す量が増える）
- [ ] ブランチの運用を決める（例：`main` は動く状態だけ。各自 `feature/xxx` で作業し、相手のレビュー後にマージ）

### フェーズ 1：並行して作る

担当は `03_roles.md` を参照。それぞれ単体で動作確認できるように作る。

- 生成担当：`MazeGenerator` 単体で、16進の文字列を print して `maze_analyzer.py` に通せるところまで
- アプリ担当：生成部分ができる前は、**手書きの小さな迷路（3x3 など）を仮データ**にして、設定の読み込み・書き出し・表示を作る

### フェーズ 2：つなぐ

- [ ] `a_maze_ing.py` から全部をつなぐ
- [ ] `maze_analyzer.py` で `PERFECT=True` と `PERFECT=False` の両方を確認する
- [ ] エラー系のテスト（`02_explanation.md` の「必ず試すケース」）を全部通す
- [ ] `make lint` がエラー 0

### フェーズ 3：仕上げとディフェンス準備

- [ ] パッケージをビルドして `.whl` をルートに置く。**空の仮想環境で入れ直して import できるか**確認する
- [ ] README を書く（役割・計画の変化・振り返りも必須）
- [ ] お互いの担当コードを相手に説明する（評価では2人とも全体を聞かれる）
- [ ] 評価中の「小さな変更」の練習（`02_explanation.md` の最後）

## 4. 毎回の確認コマンド

```bash
make lint                                       # flake8 と mypy（指定フラグ付き）
python3 a_maze_ing.py config.txt                # 実行
python3 maze_analyzer.py maze.txt               # 出力の検証（解析スクリプトはリポジトリに入れない）
python3 maze_analyzer.py maze.txt --max-dead-ends 0   # ボーナス（行き止まり 0）の確認
```

`maze_analyzer.py` は `~/Downloads/maze_analyzer.py` にある。提出物ではないのでリポジトリの外に置いて使う。

## 5. README に必要な項目（チェック用）

- [ ] 1行目（斜体）：`*This project has been created as part of the 42 curriculum by <login1>, <login2>.*`
- [ ] Description
- [ ] Instructions（install / run / build の手順）
- [ ] Resources（参考資料と、**AI をどの作業・どの部分に使ったか**）
- [ ] 設定ファイルの完全な構造と形式（追加キーも含む）
- [ ] 選んだ生成アルゴリズムと、選んだ理由
- [ ] 再利用できる部分と使い方（`MazeGenerator` の使用例・パラメータ・構造と解へのアクセス方法）
- [ ] チームとプロジェクト管理：各自の役割 / 当初の計画とその変化 / うまくいったこと・改善点 / 使ったツール
- [ ] 追加機能（複数アルゴリズム、表示オプションなど）をやったなら説明

「計画の変化」「振り返り」は最後に思い出して書くのは難しいので、フェーズが終わるたびに1〜2行メモしておく。
