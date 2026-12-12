#!/usr/bin/env python3
# 穴埋め: 終わったら日本語コメントは消す
# 使用可能: os, sys, python-dotenv, ファイル操作
import os
import sys

try:
    from dotenv import load_dotenv
# A: python-dotenv が入っていないときに出る例外（落ちずに案内する）
except ___A___:
    print("python-dotenv is not installed.")
    print("Install it with: pip install -r ex1/requirements.txt")
    sys.exit(1)

HERE = os.path.dirname(os.path.abspath(__file__))
KEYS = ["MATRIX_MODE", "DATABASE_URL", "API_KEY", "LOG_LEVEL", "ZION_ENDPOINT"]


def load_config() -> dict[str, str | None]:
    ___B___
    # B: このファイルと同じフォルダの .env を読み込む
    #    （すでにある環境変数は上書きしない = 環境変数が優先）
    config: dict[str, str | None] = {}
    for key in KEYS:
        config[key] = ___C___
        # C: 環境変数 key の値。なければ None
    return config


def env_is_ignored() -> bool:
    try:
        with open(os.path.join(HERE, ".gitignore")) as f:
            lines = f.read().splitlines()
    except OSError:
        return False
    return ___D___
    # D: .gitignore の行の中に .env があるか


def oracle() -> None:
    print("ORACLE STATUS: Consulting the configuration...")
    config = load_config()
    for key in KEYS:
        if config[key] is None:
            print(f"WARNING: {key} is not set, using default")
    mode = config["MATRIX_MODE"] or "development"
    production = mode == "production"
    print("Configuration loaded:")
    print(f"Mode: {mode}")
    if config["DATABASE_URL"] is None:
        print("Database: Not configured")
    elif production:
        print("Database: Connected to production cluster")
    else:
        print("Database: Connected to local instance")
    if config["API_KEY"] is None:
        print("API Access: Missing API key")
    else:
        print("API Access: Authenticated")
    default_level = "WARNING" if production else "DEBUG"
    print(f"Log Level: {config['LOG_LEVEL'] or default_level}")
    if config["ZION_ENDPOINT"] is None:
        print("Remote Network: Offline")
    else:
        print("Remote Network: Online")
    if not production:
        print(f"Debug: config read from {os.path.join(HERE, '.env')}")
    print("Configuration security check:")
    print("[OK] No hardcoded secrets detected")
    if env_is_ignored():
        print("[OK] .env file properly ignored by git")
    else:
        print("[WARNING] .env is not listed in ex1/.gitignore")
    print("[OK] Production overrides available")
    print("The Oracle sees all configurations.")


if __name__ == "__main__":
    oracle()
