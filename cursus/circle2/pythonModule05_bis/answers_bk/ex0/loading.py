#!/usr/bin/env python3
import importlib

REAGENTS = {
    "pandas": "Data manipulation ready",
    "numpy": "Numerical computation ready",
}


def reagent_version(name: str) -> str | None:
    try:
        module = importlib.import_module(name)
    except ImportError:
        return None
    return str(getattr(module, "__version__", "unknown"))


def loading() -> None:
    print("REAGENT STATUS: Loading reagents...")
    print("Checking dependencies:")
    missing: list[str] = []
    for name, message in REAGENTS.items():
        version = reagent_version(name)
        if version is None:
            print(f"[MISSING] {name} - not installed")
            missing.append(name)
        else:
            print(f"[OK] {name} ({version}) - {message}")
    print("pip vs Poetry:")
    print("requirements.txt declares what to install; "
          "pip resolves it at install time.")
    print("pyproject.toml declares the same constraints, "
          "and Poetry pins the resolved")
    print("versions in poetry.lock so every install is identical.")
    if missing == []:
        print("All reagents present and accounted for.")
        return
    print(f"Missing reagents: {', '.join(missing)}")
    print("Install them with pip:")
    print("pip install -r ex0/requirements.txt")
    print("or with Poetry:")
    print("cd ex0 && poetry install && poetry run python loading.py")


if __name__ == "__main__":
    loading()
