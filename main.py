"""Mosquito one-liner entry: write the chosen line to entry.txt verbatim."""
import os as _os
from pathlib import Path as _Path

ENTRY_TEXT = '3:07 a.m. by the charging cable: bit your thumb mid-scroll. Welcome back to the feed.'


def emit_entry():
    target_dir = _Path(_os.environ.get("OUTPUT_DIR", "/output"))
    target_dir.mkdir(parents=True, exist_ok=True)
    (target_dir / "entry.txt").write_text(ENTRY_TEXT, encoding="utf-8")


if __name__ == "__main__":
    emit_entry()
