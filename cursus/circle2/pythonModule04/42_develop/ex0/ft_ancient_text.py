#!/usr/bin/env python3
import sys
import typing


def ancient_text() -> None:
    if len(sys.argv) != 2:
        print(f"Usage: {sys.argv[0]} <file>")
        return
    name = sys.argv[1]
    print("=== Cyber Archives Recovery ===")
    print(f"Accessing file '{name}'")
    try:
        f: typing.IO[str] = open(name, "r")
    except OSError as e:
        print(f"Error opening file '{name}': {e}")
        return
    try:
        content = f.read()
    except (OSError, UnicodeDecodeError) as e:
        print(f"Error reading file '{name}': {e}")
        return
    finally:
        f.close()
    print("---")
    print()
    print(content, end="")
    if content != "" and not content.endswith("\n"):
        print()
    print()
    print("---")
    print(f"File '{name}' closed.")


if __name__ == "__main__":
    ancient_text()
