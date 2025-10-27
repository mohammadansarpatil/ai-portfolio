"""
Health check for the AI portfolio environment.
Run: python -m app.health_check
"""

from importlib import import_module
import sys
import platform

REQUIRED = [
    ("black", "__version__"),
    ("ruff", "__version__"),
    ("pre_commit", "__version__"),
]

OPTIONAL = [
    ("numpy", "__version__"),
    ("pandas", "__version__"),
    ("sklearn", "__version__"),
    ("lightgbm", "__version__"),
    ("xgboost", "__version__"),
    ("fastapi", "__version__"),
    ("uvicorn", "__version__"),
]


def show_versions(pkgs):
    rows = []
    for name, attr in pkgs:
        try:
            mod = import_module(name.replace("-", "_"))
            ver = getattr(mod, attr, "unknown")
            rows.append((name, str(ver)))
        except Exception as e:
            rows.append((name, f"NOT INSTALLED ({e.__class__.__name__})"))
    return rows


def main():
    print("=== SYSTEM ===")
    print("Python:", sys.version.split()[0])
    print("Interpreter:", sys.executable)
    print("Platform:", platform.platform())
    print()

    print("=== REQUIRED TOOLING ===")
    for k, v in show_versions(REQUIRED):
        print(f"{k:12s} -> {v}")
    print()

    print("=== OPTIONAL LIBS (will be added as we progress) ===")
    for k, v in show_versions(OPTIONAL):
        print(f"{k:12s} -> {v}")

    print("\nHealth check complete.")
    print("Tip: install libs incrementally as we enter new bits.")
    print(
        "If a package shows NOT INSTALLED, that's fine unless today's bit depends on it."
    )


if __name__ == "__main__":
    main()
