"""Application entry point.

Run in development:
    flet run main.py

Package for Windows:
    flet pack main.py --name CET-Glass-Lab ...
"""
from __future__ import annotations

import os
import sys
from pathlib import Path

import flet as ft

from cetapp.app import main as app_main


def _use_bundled_flet_view() -> None:
    """Launch the desktop client shipped inside the PyInstaller bundle.

    Without this, Flet falls back to ~/.flet/client and, on a clean VM with no
    cache, tries to download the client from GitHub at startup. Offline VMs
    then crash with WinError 10061 before the first frame is shown.
    """
    if not getattr(sys, "frozen", False):
        return
    meipass = getattr(sys, "_MEIPASS", "")
    if not meipass:
        return
    view_dir = Path(meipass) / "flet_desktop" / "app" / "flet"
    if (view_dir / "flet.exe").is_file():
        os.environ.setdefault("FLET_VIEW_PATH", str(view_dir))


def self_check() -> int:
    """Import the bundled runtime; a frozen build fails here if anything is missing."""
    checks: list[tuple[str, str | None]] = []
    for name in ("flet", "flet_audio", "pypdf", "reportlab", "faster_whisper", "ctranslate2", "tokenizers", "av", "numpy"):
        try:
            module = __import__(name)
            checks.append((name, str(getattr(module, "__version__", "?"))))
        except Exception as exc:
            checks.append((f"{name}: {exc}", None))
    try:
        from cetapp import audio_playback, listening_media, listening_split  # noqa: F401
        from cetapp.app import main as _main  # noqa: F401

        checks.append(("cetapp", "ok"))
    except Exception as exc:
        checks.append((f"cetapp: {exc}", None))
    failed = False
    for name, version in checks:
        if version is None:
            failed = True
            print(f"[FAIL] {name}", flush=True)
        else:
            print(f"[ok]   {name} {version}", flush=True)
    return 1 if failed else 0


def main(page: ft.Page) -> None:
    app_main(page)


if __name__ == "__main__":
    if "--self-check" in sys.argv:
        raise SystemExit(self_check())
    _use_bundled_flet_view()
    ft.run(main, assets_dir="assets")
