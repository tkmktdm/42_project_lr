#!/bin/bash
# =============================================================
# test_python02.sh — pythonModule02 (Garden Guardian) テストスクリプト
# 使い方: bash cursus/circle2/pythonModule02/tests/test_python02.sh [ex番号]
#   別の場所の解答を試す: SRC_DIR=/path/to/42_develop bash test_python02.sh
#
# Makefile はない課題なので、Python で各ファイルを直接実行・import する。
# 確認内容（ファイルごと）
#   1. flake8 / mypy --strict（ex2 の str + int の1件だけは意図的なので許可）
#   2. 使用可能関数（import 禁止・許可外の関数呼び出し）
#      super() も Module 01 で使用可能関数として明記されていたので、ex3/ex4 では FAIL
#   3. python3 で直接実行して落ちない・出力が PDF の実行例と一致
#   4. 動作テスト（境界値・例外の型・継承・finally など）
# 判定: [OK] / [FAIL] / [WARN]（失敗に数えない）/ [SKIP]（未作成・穴が残っている）
#
# 【自分でカスタマイズできる箇所】
#   runner 内の「カスタマイズここから/ここまで」ブロック
#   テストの追加: t("名前", lambda: 条件式) を1行足すだけ
# =============================================================
export PATH="$PATH:$HOME/.local/bin"
export PYTHONDONTWRITEBYTECODE=1  # 提出ディレクトリに __pycache__ を作らない
SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
SRC_DIR="${SRC_DIR:-$SCRIPT_DIR/../42_develop}"
TMP_DIR="$(mktemp -d)"
trap 'rm -rf "$TMP_DIR"' EXIT
RUNNER="$TMP_DIR/runner.py"

cat > "$RUNNER" <<'PYTHON'
import ast
import contextlib
import importlib.util
import io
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


def out(fn, *args):
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        fn(*args)
    return buf.getvalue()


def raises(exc_name, fn, *args, msg=None):
    """fn(*args) が exc_name という名前の例外を投げるか（msg も一致するか）"""
    try:
        with contextlib.redirect_stdout(io.StringIO()):
            fn(*args)
    except Exception as e:
        return e.__class__.__name__ == exc_name and (msg is None
                                                     or str(e) == msg)
    return False


def load():
    spec = importlib.util.spec_from_file_location("m", path)
    mod = importlib.util.module_from_spec(spec)
    with contextlib.redirect_stdout(io.StringIO()):
        spec.loader.exec_module(mod)
    return mod


tree = ast.parse(open(path, encoding="utf-8").read())


def tries(func):
    """関数 func の中の try 文の一覧"""
    for n in ast.walk(tree):
        if isinstance(n, ast.FunctionDef) and n.name == func:
            return [x for x in ast.walk(n) if isinstance(x, ast.Try)]
    return []


# ===== カスタマイズここから =====
ALLOWED = {
    "ex0": {"int", "print"},
    "ex1": {"int", "print"},
    "ex2": {"print", "open", "int"},
    "ex3": {"print"},
    "ex4": {"print"},          # str.capitalize() はメソッドなので対象外
}
EXPECTED = {
    "ex0": """=== Garden Temperature ===
Input data is '25'
Temperature is now 25°C
Input data is 'abc'
Caught input_temperature error: invalid literal for int() with base 10: 'abc'
All tests completed - program didn't crash!
""",
    "ex1": """=== Garden Temperature Checker ===
Input data is '25'
Temperature is now 25°C
Input data is 'abc'
Caught input_temperature error: invalid literal for int() with base 10: 'abc'
Input data is '100'
Caught input_temperature error: 100°C is too hot for plants (max 40°C)
Input data is '-50'
Caught input_temperature error: -50°C is too cold for plants (min 0°C)
All tests completed - program didn't crash!
""",
    "ex2": """=== Garden Error Types Demo ===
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
""",
    "ex3": """=== Custom Garden Errors Demo ===
Testing PlantError...
Caught PlantError: The tomato plant is wilting!
Testing WaterError...
Caught WaterError: Not enough water in the tank!
Testing catching all garden errors...
Caught GardenError: The tomato plant is wilting!
Caught GardenError: Not enough water in the tank!
All custom error types work correctly!
""",
    "ex4": """=== Garden Watering System ===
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
""",
}


def test_ex0(m):
    t("input_temperature('25') == 25 (int)",
      lambda: m.input_temperature("25") == 25
      and isinstance(m.input_temperature("25"), int))
    t("input_temperature('abc') → ValueError",
      lambda: raises("ValueError", m.input_temperature, "abc"))
    t("test_temperature() の中に try/except がある",
      lambda: any(x.handlers for x in tries("test_temperature")))


def test_ex1(m):
    for v in ["0", "25", "40"]:
        t(f"input_temperature('{v}') == {v}（境界を含む）",
          lambda v=v: m.input_temperature(v) == int(v))
    t("'41' → ValueError（too hot）", lambda: raises(
        "ValueError", m.input_temperature, "41",
        msg="41°C is too hot for plants (max 40°C)"))
    t("'-1' → ValueError（too cold）", lambda: raises(
        "ValueError", m.input_temperature, "-1",
        msg="-1°C is too cold for plants (min 0°C)"))
    t("'abc' → ValueError",
      lambda: raises("ValueError", m.input_temperature, "abc"))
    t("input_temperature の中で raise している", lambda: any(
        isinstance(x, ast.Raise) for n in ast.walk(tree)
        if isinstance(n, ast.FunctionDef) and n.name == "input_temperature"
        for x in ast.walk(n)))


def test_ex2(m):
    for i, name in enumerate(["ValueError", "ZeroDivisionError",
                              "FileNotFoundError", "TypeError"]):
        t(f"garden_operations({i}) → {name}",
          lambda i=i, name=name: raises(name, m.garden_operations, i))
    t("garden_operations(4) は例外なしで None を返す",
      lambda: m.garden_operations(4) is None)
    t("garden_operations(-1) も例外なし",
      lambda: m.garden_operations(-1) is None)
    t("1つの try で複数の例外を捕まえている（except を複数 or タプル）",
      lambda: any(len(x.handlers) >= 2
                  or any(isinstance(h.type, ast.Tuple) for h in x.handlers)
                  for x in tries("test_error_types")))


def test_ex3(m):
    t("PlantError, WaterError は GardenError を継承",
      lambda: issubclass(m.PlantError, m.GardenError)
      and issubclass(m.WaterError, m.GardenError))
    t("GardenError は Exception を継承",
      lambda: issubclass(m.GardenError, Exception))
    t("PlantError() のデフォルトメッセージ",
      lambda: str(m.PlantError()) != "")
    t("WaterError() のデフォルトメッセージ",
      lambda: str(m.WaterError()) != "")
    t("GardenError() のデフォルトメッセージ",
      lambda: str(m.GardenError()) != "")
    t("デフォルトメッセージがクラスごとに違う",
      lambda: len({str(m.GardenError()), str(m.PlantError()),
                   str(m.WaterError())}) == 3)
    t("メッセージを渡せばそれが使われる",
      lambda: str(m.PlantError("abc")) == "abc")

    def catch_plant_by_garden():
        try:
            raise m.PlantError()
        except m.GardenError:
            return True

    def water_not_caught_by_plant():
        try:
            try:
                raise m.WaterError()
            except m.PlantError:
                return False
        except m.WaterError:
            return True

    t("except GardenError で PlantError を捕まえられる", catch_plant_by_garden)
    t("except PlantError では WaterError を捕まえられない",
      water_not_caught_by_plant)


def test_ex4(m):
    t("water_plant('Tomato') → 'Watering Tomato: [OK]'",
      lambda: out(m.water_plant, "Tomato") == "Watering Tomato: [OK]\n")
    for bad in ["lettuce", "TOMATO", "tOmato"]:
        t(f"water_plant('{bad}') → PlantError", lambda bad=bad: raises(
            "PlantError", m.water_plant, bad,
            msg=f"Invalid plant name to water: '{bad}'"))
    t("PlantError は GardenError を継承",
      lambda: issubclass(m.PlantError, m.GardenError))
    t("エラー後に残りの植物へ水をやらない", lambda: "Carrots" not in out(
        m.test_watering_system, ["Tomato", "lettuce", "Carrots"]))
    t("エラーがあっても最後に Closing が出る", lambda: out(
        m.test_watering_system, ["lettuce"]).endswith(
        "Closing watering system\n"))
    t("エラーがなくても最後に Closing が出る", lambda: out(
        m.test_watering_system, ["Tomato"]).endswith(
        "Closing watering system\n"))
    t("Closing は finally ブロックの中で表示している", lambda: any(
        "Closing watering system" in ast.unparse(s)
        for x in tries("test_watering_system") for s in x.finalbody))
# ===== カスタマイズここまで =====


# --- 使用可能関数 ---
names = ALLOWED[ex] | {n.name for n in ast.walk(tree)
                       if isinstance(n, (ast.FunctionDef, ast.ClassDef))}
names |= {a.arg for n in ast.walk(tree) if isinstance(n, ast.arguments)
          for a in n.args}
# 組み込み例外（ValueError など）は subject で使用可と明記されている
import builtins
names |= {k for k, v in vars(builtins).items()
          if isinstance(v, type) and issubclass(v, BaseException)}
names |= {t_.id for n in ast.walk(tree) if isinstance(n, ast.For)
          for t_ in ast.walk(n.target) if isinstance(t_, ast.Name)}
bad = []
for n in ast.walk(tree):
    if isinstance(n, (ast.Import, ast.ImportFrom)):
        bad.append(f"line {n.lineno}: import")
    if isinstance(n, ast.Call) and isinstance(n.func, ast.Name):
        if n.func.id not in names:
            bad.append(f"line {n.lineno}: {n.func.id}()")
if bad:
    ng("使用可能関数外: " + ", ".join(bad))
else:
    ok("使用可能関数のみ")
if not any(isinstance(n, ast.If) and "__name__" in ast.unparse(n.test)
           for n in tree.body):
    ng('if __name__ == "__main__": がない')

# --- 直接実行 ---
res = subprocess.run([sys.executable, path], capture_output=True, text=True,
                     cwd="/")
if res.returncode != 0:
    ng("python3 で実行すると落ちる\n" + res.stderr)
elif res.stdout == EXPECTED[ex]:
    ok("出力が PDF の実行例と一致")
else:
    ng("出力が PDF の実行例と違う")
    import difflib
    sys.stdout.writelines(difflib.unified_diff(
        EXPECTED[ex].splitlines(True), res.stdout.splitlines(True),
        "PDF", "yours"))

# --- 動作テスト ---
try:
    globals()[f"test_{ex}"](load())
except Exception as e:
    ng(f"import に失敗: {e.__class__.__name__}: {e}")
sys.exit(1 if fails else 0)
PYTHON

NAMES=(ft_first_exception ft_raise_exception ft_different_errors
       ft_custom_errors ft_finally_block)
GREEN=$'\033[32m'; RED=$'\033[31m'; YELLOW=$'\033[33m'; CYAN=$'\033[36m'; RESET=$'\033[0m'
TOTAL_FAIL=0
for i in 0 1 2 3 4; do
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
    MY="$(mypy --strict --cache-dir=/dev/null "$f" 2>&1)"
    if [ "$i" = 2 ]; then
        ERR="$(echo "$MY" | grep 'error:' | grep -v '"str" and "int"')"
    else
        ERR="$(echo "$MY" | grep 'error:')"
    fi
    if [ -z "$ERR" ]; then
        echo "${GREEN}[OK]${RESET} mypy --strict$([ "$i" = 2 ] && echo '（str + int の1件は意図的）')"
    else
        echo "${RED}[FAIL]${RESET} mypy --strict"; echo "$ERR"; fail=1
    fi
    python3 "$RUNNER" "ex$i" "$f" || fail=1
    perl -CSD -ne '$f=1 if /\p{Han}|\p{Hiragana}|\p{Katakana}/; END{exit !$f}' "$f" \
        && echo "${YELLOW}[WARN]${RESET} 日本語コメントが残っている（提出前に消す）"
    [ $fail = 1 ] && TOTAL_FAIL=$((TOTAL_FAIL + 1))
done
echo
if [ $TOTAL_FAIL = 0 ]; then echo "${GREEN}ALL PASSED${RESET}（SKIP は除く）"; else echo "${RED}$TOTAL_FAIL file(s) FAILED${RESET}"; fi
exit $TOTAL_FAIL
