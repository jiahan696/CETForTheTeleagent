"""Application entry point.

Run in development:
    flet run main.py

Package for Windows:
    flet pack main.py --name CET-Glass-Lab ...

Self check (used by the release workflow and for troubleshooting):
    CET-Glass-Lab.exe --self-check
exits with code 0 only when every bundled runtime dependency imports.
"""
from __future__ import annotations

import sys


def self_check() -> int:
    """Import the bundled stack; a frozen build fails here if something is missing."""
    checks: list[tuple[str, str | None]] = []
    try:
        import flet

        checks.append(("flet", getattr(flet, "__version__", "?")))
    except Exception as exc:  # pragma: no cover - packaging guard
        checks.append((f"flet: {exc}", None))
    for name in ("pypdf", "faster_whisper", "ctranslate2", "tokenizers", "av", "numpy"):
        try:
            module = __import__(name)
            checks.append((name, getattr(module, "__version__", "?")))
        except Exception as exc:  # pragma: no cover - packaging guard
            checks.append((f"{name}: {exc}", None))

    try:
        from cetapp.app import main as _main  # noqa: F401
        from cetapp import rules_engine, skill_bridge  # noqa: F401

        checks.append(("cetapp", "ok"))
    except Exception as exc:  # pragma: no cover
        checks.append((f"cetapp: {exc}", None))

    failed = False
    for name, version in checks:
        if version is None:
            failed = True
            print(f"[FAIL] {name}", flush=True)
        else:
            print(f"[ok]   {name} {version}", flush=True)
    return 1 if failed else 0


if __name__ == "__main__":
    if "--self-check" in sys.argv:
        raise SystemExit(self_check())

    import flet as ft

    from cetapp.app import main as app_main

    def main(page: ft.Page) -> None:
        app_main(page)

    ft.run(main, assets_dir="assets")
