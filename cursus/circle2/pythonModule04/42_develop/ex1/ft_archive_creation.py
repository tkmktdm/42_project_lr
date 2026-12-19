#!/usr/bin/env python3
import sys
import typing


def read_archive(name: str) -> str | None:
    print(f"Accessing file '{name}'")
    try:
        f: typing.IO[str] = open(name)
    except OSError as e:
        print(f"Error opening file '{name}': {e}")
        return None
    try:
        content = f.read()
    except (OSError, UnicodeDecodeError) as e:
        print(f"Error reading file '{name}': {e}")
        return None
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
    return content


def transform(content: str) -> str:
    result = ""
    for line in content.splitlines():
        result += line + "#\n"
    return result


def save_archive(name: str, content: str) -> None:
    print(f"Saving data to '{name}'")
    try:
        f: typing.IO[str] = open(name, "w")
    except OSError as e:
        print(f"Error opening file '{name}': {e}")
        print("Data not saved.")
        return
    try:
        try:
            f.write(content)
        finally:
            f.close()
    except OSError as e:
        print(f"Error writing file '{name}': {e}")
        print("Data not saved.")
        return
    print(f"Data saved in file '{name}'.")


def archive_creation() -> None:
    if len(sys.argv) != 2:
        print(f"Usage: {sys.argv[0]} <file>")
        return
    print("=== Cyber Archives Recovery & Preservation ===")
    content = read_archive(sys.argv[1])
    if content is None:
        return
    new_content = transform(content)
    print()
    print("Transform data:")
    print("---")
    print()
    print(new_content, end="")
    print()
    print("---")
    try:
        name = input("Enter new file name (or empty): ")
    except EOFError:
        name = ""
    if name == "":
        print("Not saving data.")
        return
    save_archive(name, new_content)


if __name__ == "__main__":
    archive_creation()
