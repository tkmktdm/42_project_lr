#!/bin/bash
# =============================================================
# test_python03.sh — pythonModule03 (Data Quest) テストスクリプト
# 使い方: bash cursus/circle2/pythonModule03/tests/test_python03.sh [ex番号]
#   別の場所の解答を試す: SRC_DIR=/path/to/42_develop bash test_python03.sh
#   使う python を変える:  PYTHON=/path/to/python3 bash test_python03.sh
#
# Makefile はない課題なので、Python で各ファイルを直接実行・import する。
# 確認内容（ファイルごと）
#   1. flake8 / mypy --strict
#   2. 使用可能関数（組み込み関数・import・モジュールの関数）
#      + データ構造の解禁順（set は ex3、dict は ex4 から）
#   3. python3 で直接実行して落ちない・出力が PDF の実行例と一致
#      （ランダムな ex3/ex5/ex6 は、出力の中身が計算として正しいかを確認）
#   4. 境界・異常系（引数なし、不正な値の混在、同数のとき など）
# 判定: [OK] / [FAIL] / [WARN]（失敗に数えない）/ [SKIP]（未作成・穴が残っている）
#
# 【自分でカスタマイズできる箇所】
#   runner 内の「カスタマイズここから/ここまで」ブロック
#   テストの追加: t("名前", lambda: 条件式) を1行足すだけ
#   run(args, stdin) で python3 ファイル名 args を実行した出力が得られる
# =============================================================
export PATH="$PATH:$HOME/.local/bin"
export PYTHONDONTWRITEBYTECODE=1  # 提出ディレクトリに __pycache__ を作らない
PYTHON="${PYTHON:-python3}"
SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
SRC_DIR="${SRC_DIR:-$SCRIPT_DIR/../42_develop}"
TMP_DIR="$(mktemp -d)"
trap 'rm -rf "$TMP_DIR"' EXIT
RUNNER="$TMP_DIR/runner.py"

cat > "$RUNNER" <<'PYTHON'
import ast
import builtins
import contextlib
import difflib
import importlib.util
import inspect
import io
import os
import re
import subprocess
import sys

G, R, Y, N = "\033[32m", "\033[31m", "\033[33m", "\033[0m"
ex, path = sys.argv[1], sys.argv[2]
fails = 0


def ok(msg):
    print(f"{G}[OK]{N} {msg}")


def ng(msg):
    global fails
    fails += 1
    print(f"{R}[FAIL]{N} {msg}")


def warn(msg):
    print(f"{Y}[WARN]{N} {msg}")


def t(name, fn):
    try:
        res = fn()
    except Exception as e:  # テスト自体が落ちたら FAIL
        ng(f"{name}  ({e.__class__.__name__}: {e})")
        return
    ok(name) if res else ng(name)


def run(args=(), stdin=""):
    """python3 ファイル名 args を、ファイルのあるディレクトリで実行する"""
    res = subprocess.run(
        [sys.executable, os.path.basename(path), *args], input=stdin,
        capture_output=True, text=True, cwd=os.path.dirname(path),
        timeout=10)
    if res.returncode != 0 or "Traceback" in res.stderr:
        raise RuntimeError("落ちた:\n" + res.stderr)
    return res.stdout


def same(name, args, expected, stdin=""):
    try:
        got = run(args, stdin)
    except Exception as e:
        ng(f"{name}  {e}")
        return
    if got == expected:
        ok(name)
    else:
        ng(name)
        sys.stdout.writelines(difflib.unified_diff(
            expected.splitlines(True), got.splitlines(True), "PDF", "yours"))


def load():
    spec = importlib.util.spec_from_file_location("m", path)
    mod = importlib.util.module_from_spec(spec)
    with contextlib.redirect_stdout(io.StringIO()):
        spec.loader.exec_module(mod)
    return mod


def lines_after(out, label):
    """'label: 値' の行の値を Python のリテラルとして読む"""
    for line in out.splitlines():
        if line.startswith(label):
            return ast.literal_eval(line[len(label):].strip())
    raise ValueError(f"'{label}' の行がない")


tree = ast.parse(open(path, encoding="utf-8").read())

# ===== カスタマイズここから =====
EX_NUM = int(ex[2:])
# 組み込み関数（名前で呼ぶもの）。int / float / str は全課題で使用可
ALLOWED = {
    "ex0": {"len", "print"},
    "ex1": {"len", "sum", "max", "min", "print"},
    "ex2": {"input", "round", "print"},
    "ex3": {"len", "print", "set"},
    "ex4": {"len", "print", "sum", "list", "round"},
    "ex5": {"next", "range", "len", "print"},
    "ex6": {"print", "len", "sum", "round"},
}
MODULES = {
    "ex0": {"sys": {"argv"}},
    "ex1": {"sys": {"argv"}},
    "ex2": {"math": {"sqrt"}},
    "ex3": {"random": None},           # None = random.* 何でも可
    "ex4": {"sys": {"argv"}},
    "ex5": {"typing": {"Generator"}, "random": None},
    "ex6": {"random": None},
}
# 使用可能リストにないメソッド（型は判定できないので名前で WARN）
SUSPICIOUS_METHODS = {
    "ex3": {"add", "update", "issubset", "issuperset", "symmetric_difference",
            "intersection_update", "difference_update"},
    "ex4": {"items", "get", "setdefault", "pop", "popitem", "copy"},
}

EX0_EXPECTED = [
    ((), """=== Command Quest ===
Program name: ft_command_quest.py
No arguments provided!
Total arguments: 1
"""),
    (("hello", "world", "42"), """=== Command Quest ===
Program name: ft_command_quest.py
Arguments received: 3
Argument 1: hello
Argument 2: world
Argument 3: 42
Total arguments: 4
"""),
    (("Data Quest",), """=== Command Quest ===
Program name: ft_command_quest.py
Arguments received: 1
Argument 1: Data Quest
Total arguments: 2
"""),
]
EX1_USAGE = ("No scores provided. "
             "Usage: python3 ft_score_analytics.py <score1> <score2> ...\n")
EX1_EXPECTED = [
    (("1500", "2300", "1800", "2100", "1950"), """=== Player Score Analytics ===
Scores processed: [1500, 2300, 1800, 2100, 1950]
Total players: 5
Total score: 9650
Average score: 1930.0
High score: 2300
Low score: 1500
Score range: 800
"""),
    ((), "=== Player Score Analytics ===\n" + EX1_USAGE),
    (("ab", "ac"), """=== Player Score Analytics ===
Invalid parameter: 'ab'
Invalid parameter: 'ac'
""" + EX1_USAGE),
]
EX2_PROMPT = "Enter new coordinates as floats in format 'x,y,z': "
EX2_EXPECTED = (
    "=== Game Coordinate System ===\n"
    "Get a first set of coordinates\n"
    f"{EX2_PROMPT}Invalid syntax\n"
    f"{EX2_PROMPT}Got a first tuple: (1.0, 2.5, 3.0)\n"
    "It includes: X=1.0, Y=2.5, Z=3.0\n"
    "Distance to center: 4.0311\n"
    "Get a second set of coordinates\n"
    f"{EX2_PROMPT}Error on parameter 'abc': "
    "could not convert string to float: 'abc'\n"
    f"{EX2_PROMPT}Distance between the 2 sets of coordinates: 4.9244\n")
EX4_EXPECTED = """=== Inventory System Analysis ===
Redundant item 'sword' - discarding
Error - invalid parameter 'hello'
Quantity error for 'key': invalid literal for int() with base 10: 'value'
Got inventory: {'sword': 1, 'potion': 5, 'shield': 2, 'armor': 3, 'helmet': 1}
Item list: ['sword', 'potion', 'shield', 'armor', 'helmet']
Total quantity of the 5 items: 12
Item sword represents 8.3%
Item potion represents 41.7%
Item shield represents 16.7%
Item armor represents 25.0%
Item helmet represents 8.3%
Item most abundant: potion with quantity 5
Item least abundant: sword with quantity 1
Updated inventory: {'sword': 1, 'potion': 5, 'shield': 2, 'armor': 3, \
'helmet': 1, 'magic_item': 1}
"""


def test_ex0(m):
    for args, exp in EX0_EXPECTED:
        same(f"実行例: {' '.join(args) or '(引数なし)'}", args, exp)


def test_ex1(m):
    for args, exp in EX1_EXPECTED:
        same(f"実行例: {' '.join(args) or '(引数なし)'}", args, exp)
    t("正しい値と不正な値の混在 → 不正な値だけ捨てて続行", lambda: (
        lambda o: "Invalid parameter: 'abc'" in o
        and "Scores processed: [10, 20]" in o
        and "Total score: 30" in o and "Average score: 15.0" in o
        and "Score range: 10" in o)(run(["10", "abc", "20"])))
    t("小数 '1.5' は不正な値として捨てる",
      lambda: "Invalid parameter: '1.5'" in run(["1.5", "3"]))
    t("負の数もスコアとして扱える", lambda: (
        lambda o: "Low score: -5" in o and "Score range: 10" in o)(
        run(["-5", "5"])))
    t("1つだけ → 範囲 0", lambda: "Score range: 0" in run(["42"]))
    t("スコアをリストに入れている（list の append / リテラル）", lambda: any(
        isinstance(n, ast.List) or (isinstance(n, ast.Attribute)
                                    and n.attr == "append")
        for n in ast.walk(tree)))


def test_ex2(m):
    same("実行例（標準入力）", (),
         EX2_EXPECTED, "hello world\n1.0 , 2.5, 3.0\n4,abc,5\n4,5,6\n")
    t("'1,2' と '1,2,3,4' は Invalid syntax で再入力", lambda: run(
        stdin="1,2\n1,2,3,4\n0,0,0\n3,4,0\n").count("Invalid syntax") == 2)
    t("(0,0,0) → 中心まで 0.0 / (3,4,0) との距離 5.0", lambda: (
        lambda o: "Distance to center: 0.0" in o
        and "coordinates: 5.0" in o)(run(stdin="0,0,0\n3,4,0\n")))
    t("負の値・空白入り ' -1 , -2 , -2' → 中心まで 3.0", lambda: (
        "Distance to center: 3.0" in run(stdin=" -1 , -2 , -2\n0,0,0\n")))
    t("入力が途中で終わっても（Ctrl-D）落ちない",
      lambda: run(stdin="hello\n") is not None)
    t("get_player_pos() がタプルを返す", lambda: isinstance(
        _call_with_input(m.get_player_pos, "1,2,3\n"), tuple)
      and _call_with_input(m.get_player_pos, "1,2,3\n") == (1.0, 2.0, 3.0))


def _call_with_input(fn, text):
    old = sys.stdin
    sys.stdin = io.StringIO(text)
    try:
        with contextlib.redirect_stdout(io.StringIO()):
            return fn()
    finally:
        sys.stdin = old


def test_ex3(m):
    t("gen_player_achievements() は set を返す",
      lambda: isinstance(m.gen_player_achievements(), set))
    t("呼ぶたびに中身が変わる（ランダム）", lambda: len(
        {frozenset(m.gen_player_achievements()) for _ in range(20)}) > 1)
    try:
        out = run()
    except Exception as e:
        ng(f"実行できない  {e}")
        return
    players = {}
    for line in out.splitlines():
        mt = re.match(r"^Player (\w+): (.*)$", line)
        if mt:
            players[mt.group(1)] = ast.literal_eval(mt.group(2))
    t("4人以上のプレイヤー", lambda: len(players) >= 4)
    t("各プレイヤーの実績は set で表示されている",
      lambda: all(isinstance(v, set) for v in players.values()))
    union = set().union(*players.values())
    t("All distinct = 全員の和集合",
      lambda: lines_after(out, "All distinct achievements:") == union)
    t("Common = 全員の積集合", lambda: _setv(
        lines_after(out, "Common achievements:"))
      == set.intersection(*players.values()))
    for name, ach in players.items():
        others = set().union(*[v for k, v in players.items() if k != name])
        t(f"Only {name} has = 自分 - 他の全員", lambda name=name, ach=ach,
          others=others: _setv(lines_after(out, f"Only {name} has:"))
          == ach - others)
    missing = {k: _setv(lines_after(out, f"{k} is missing:"))
               for k in players}
    t("is missing: 自分の実績と重ならず、合わせると全実績になる", lambda: all(
        not (missing[k] & players[k]) for k in players)
      and len({frozenset(missing[k] | players[k]) for k in players}) == 1)
    # 空にならない確率（subject: 空にならない可能性が高くなるよう調整）
    empty = 0
    for _ in range(30):
        o = run()
        if "set()" in o:
            empty += 1
    msg = f"30回中 {empty} 回、どれかの集合が set() になった"
    ok(msg) if empty <= 15 else warn(msg + "（数を調整すると良い）")


def _setv(v):
    return set() if v == set() else v


def test_ex4(m):
    same("実行例", ("sword:1", "potion:5", "shield:2", "armor:3", "helmet:1",
                    "sword:2", "hello", "key:value"), EX4_EXPECTED)
    t("同数なら先に出たものを選ぶ（most / least とも）", lambda: (
        lambda o: "most abundant: b with quantity 2" in o
        and "least abundant: a with quantity 1" in o)(
        run(["a:1", "b:2", "c:2", "d:1"])))
    t("'a:1:2' は invalid parameter", lambda: "Error - invalid parameter "
      "'a:1:2'" in run(["a:1:2", "b:1"]))
    t("引数なしでも落ちない", lambda: run() is not None)
    t("数量 0 だけでも落ちない（0 で割らない）", lambda: run(["a:0"]) is not None)
    t("数量は int で保存（Got inventory に ' が付かない）",
      lambda: "{'a': 3}" in run(["a:3"]))
    t("dict を使っている", lambda: any(
        isinstance(n, ast.Dict) for n in ast.walk(tree)))


def test_ex5(m):
    t("gen_event はジェネレータ関数",
      lambda: inspect.isgeneratorfunction(m.gen_event))
    t("consume_event はジェネレータ関数",
      lambda: inspect.isgeneratorfunction(m.consume_event))
    t("next(gen_event()) は (str, str) のタプル", lambda: (
        lambda e: isinstance(e, tuple) and len(e) == 2
        and all(isinstance(x, str) for x in e))(next(m.gen_event())))
    t("gen_event は終わらない（2000回 next できる）", lambda: (
        lambda g: all(next(g) for _ in range(2000)))(m.gen_event()))

    def consume_all():
        lst = [("a", "x"), ("b", "y"), ("c", "z")]
        got = [e for e in m.consume_event(lst)]
        return sorted(got) == [("a", "x"), ("b", "y"), ("c", "z")] \
            and lst == []
    t("consume_event は全要素を1回ずつ出し、リストを空にする", consume_all)
    try:
        out = run()
    except Exception as e:
        ng(f"実行できない  {e}")
        return
    lines = out.splitlines()
    t("1行目が見出し", lambda: lines[0] == "=== Game Data Stream Processor ===")
    t("Event 0 〜 Event 999 の1000行", lambda: all(
        re.fullmatch(rf"Event {i}: Player \S+ did action \S+", lines[i + 1])
        for i in range(1000)))
    built = lines_after(out, "Built list of 10 events:")
    t("10個のタプルのリスト", lambda: len(built) == 10
      and all(isinstance(e, tuple) for e in built))

    def check_consume():
        rest = list(built)
        pairs = lines[1002:]
        if len(pairs) != 20:
            return False
        for i in range(0, 20, 2):
            got = ast.literal_eval(pairs[i].split(": ", 1)[1])
            remains = ast.literal_eval(pairs[i + 1].split(": ", 1)[1])
            # 同じイベントが複数あるとき、どれを取り除いてもよい
            if not any(rest[j] == got and rest[:j] + rest[j + 1:] == remains
                       for j in range(len(rest))):
                return False
            rest = remains
        return rest == []
    t("Got / Remains が10回続き、取り出した分だけ減って最後は []",
      check_consume)
    t("consume_event を for .. in .. で直接使っている", lambda: any(
        isinstance(n, ast.For) and isinstance(n.iter, ast.Call)
        and getattr(n.iter.func, "id", "") == "consume_event"
        for n in ast.walk(tree)))


def test_ex6(m):
    try:
        out = run()
    except Exception as e:
        ng(f"実行できない  {e}")
        return
    t("1行目が見出し",
      lambda: out.splitlines()[0] == "=== Game Data Alchemist ===")
    init = lines_after(out, "Initial list of players:")
    cap = lines_after(out, "New list with all names capitalized:")
    only = lines_after(out, "New list of capitalized names only:")
    scores = lines_after(out, "Score dict:")
    avg = float(out.split("Score average is ")[1].splitlines()[0])
    high = lines_after(out, "High scores:")
    t("元のリストに capitalize 済みとそうでない名前が混在", lambda: any(
        n == n.capitalize() for n in init)
      and any(n != n.capitalize() for n in init))
    t("全員 capitalize したリスト", lambda: cap == [
        n.capitalize() for n in init])
    t("capitalize 済みの名前だけのリスト", lambda: only == [
        n for n in init if n == n.capitalize()])
    t("Score dict のキー = capitalize したリスト、値は int", lambda: list(
        scores) == cap and all(isinstance(v, int) for v in scores.values()))
    real = sum(scores.values()) / len(scores)
    t("平均（小数第2位まで）", lambda: avg == round(real, 2))
    t("High scores = 平均より高いものだけ", lambda: high == {
        k: v for k, v in scores.items() if v > real})
    t("リスト内包表記を2つ以上", lambda: sum(
        isinstance(n, ast.ListComp) for n in ast.walk(tree)) >= 2)
    t("辞書内包表記を2つ以上", lambda: sum(
        isinstance(n, ast.DictComp) for n in ast.walk(tree)) >= 2)
    t("実行するたびにスコアが変わる（ランダム）",
      lambda: len({run() for _ in range(5)}) > 1)
# ===== カスタマイズここまで =====


# --- 使用可能関数・モジュール ---
user = {n.name for n in ast.walk(tree)
        if isinstance(n, (ast.FunctionDef, ast.ClassDef))}
exc = {k for k, v in vars(builtins).items()
       if isinstance(v, type) and issubclass(v, BaseException)}
names = ALLOWED[ex] | {"int", "float", "str"} | user | exc
mods = MODULES[ex]
bad = []
for n in ast.walk(tree):
    if isinstance(n, ast.Import):
        for a in n.names:
            if a.name not in mods:
                bad.append(f"line {n.lineno}: import {a.name}")
    if isinstance(n, ast.ImportFrom):
        bad.append(f"line {n.lineno}: from {n.module} import ...（import X の形で）")
    if isinstance(n, ast.Call) and isinstance(n.func, ast.Name):
        if n.func.id not in names:
            bad.append(f"line {n.lineno}: {n.func.id}()")
    if (isinstance(n, ast.Attribute) and isinstance(n.value, ast.Name)
            and n.value.id in mods):
        allowed_attrs = mods[n.value.id]
        if allowed_attrs is not None and n.attr not in allowed_attrs:
            bad.append(f"line {n.lineno}: {n.value.id}.{n.attr}")
if bad:
    ng("使用可能関数外: " + ", ".join(bad))
else:
    ok("使用可能関数・モジュールのみ")
sus = sorted({f"line {n.lineno}: .{n.func.attr}()" for n in ast.walk(tree)
              if isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute)
              and n.func.attr in SUSPICIOUS_METHODS.get(ex, set())})
if sus:
    warn("使用可能リストにないメソッドかも: " + ", ".join(sus))
# データ構造の解禁順（subject: 課題で導入されたものだけ使える）
if EX_NUM < 3 and any(isinstance(n, (ast.Set, ast.SetComp))
                      for n in ast.walk(tree)):
    ng("set は ex3 から")
if EX_NUM < 4 and any(isinstance(n, (ast.Dict, ast.DictComp))
                      for n in ast.walk(tree)):
    ng("dict は ex4 から")
if EX_NUM < 6 and any(isinstance(n, (ast.ListComp, ast.SetComp, ast.DictComp,
                                     ast.GeneratorExp))
                      for n in ast.walk(tree)):
    warn("内包表記は ex6 で導入される（それより前の課題では使わない方が安全）")
if not any(isinstance(n, ast.If) and "__name__" in ast.unparse(n.test)
           for n in tree.body):
    ng('if __name__ == "__main__": がない')

# --- 動作テスト ---
try:
    m = load()
except Exception as e:
    ng(f"import に失敗: {e.__class__.__name__}: {e}")
else:
    globals()[f"test_{ex}"](m)
sys.exit(1 if fails else 0)
PYTHON

NAMES=(ft_command_quest ft_score_analytics ft_coordinate_system
       ft_achievement_tracker ft_inventory_system ft_data_stream
       ft_data_alchemist)
GREEN=$'\033[32m'; RED=$'\033[31m'; YELLOW=$'\033[33m'; CYAN=$'\033[36m'; RESET=$'\033[0m'
TOTAL_FAIL=0
for i in 0 1 2 3 4 5 6; do
    [ -n "$1" ] && [ "$1" != "$i" ] && continue
    f="$SRC_DIR/ex$i/${NAMES[$i]}.py"
    echo "${CYAN}===== ex$i/${NAMES[$i]}.py =====${RESET}"
    if [ ! -f "$f" ]; then echo "${YELLOW}[SKIP]${RESET} ファイルなし"; continue; fi
    if grep -v '^[[:space:]]*#' "$f" | grep -q '___[A-Z]___'; then
        echo "${YELLOW}[SKIP]${RESET} 穴が残っている: $(grep -v '^[[:space:]]*#' "$f" | grep -o '___[A-Z]___' | sort -u | tr '\n' ' ')"
        continue
    fi
    fail=0
    if flake8 "$f"; then echo "${GREEN}[OK]${RESET} flake8"; else echo "${RED}[FAIL]${RESET} flake8"; fail=1; fi
    ERR="$(mypy --strict --cache-dir=/dev/null "$f" 2>&1 | grep 'error:')"
    if [ -z "$ERR" ]; then echo "${GREEN}[OK]${RESET} mypy --strict"; else echo "${RED}[FAIL]${RESET} mypy --strict"; echo "$ERR"; fail=1; fi
    "$PYTHON" "$RUNNER" "ex$i" "$f" || fail=1
    perl -CSD -ne '$f=1 if /\p{Han}|\p{Hiragana}|\p{Katakana}/; END{exit !$f}' "$f" \
        && echo "${YELLOW}[WARN]${RESET} 日本語コメントが残っている（提出前に消す）"
    [ $fail = 1 ] && TOTAL_FAIL=$((TOTAL_FAIL + 1))
done
echo
if [ $TOTAL_FAIL = 0 ]; then echo "${GREEN}ALL PASSED${RESET}（SKIP は除く）"; else echo "${RED}$TOTAL_FAIL file(s) FAILED${RESET}"; fi
exit $TOTAL_FAIL
