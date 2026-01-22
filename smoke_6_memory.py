"""Smoke test runner for `6_memory.ipynb`.

In this repo, the `*.ipynb` files are stored as percent-style scripts (cells separated by `#%%`).
This script executes that file as Python and ensures the deterministic fallback produces
step-by-step output even when Gemini quota is exhausted.

Usage:
    python smoke_6_memory.py
"""

from __future__ import annotations

from pathlib import Path


def main() -> None:
    path = Path(__file__).with_name("6_memory.ipynb")
    code = path.read_text(encoding="utf-8")

    # Execute in isolated globals.
    g: dict[str, object] = {"__name__": "__main__"}
    exec(compile(code, str(path), "exec"), g, g)


if __name__ == "__main__":
    main()

