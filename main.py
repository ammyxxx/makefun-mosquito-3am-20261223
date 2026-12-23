"""Mosquito one-liner entry: write the chosen line to entry.txt verbatim."""
import os as _os
from pathlib import Path as _Path

ENTRY_TEXT = '3:12 a.m., off the curtain hem: bit your eyelid and out-woke your alarm clock.'


def emit_entry():
    target_dir = _Path(_os.environ.get("OUTPUT_DIR", "/output"))
    target_dir.mkdir(parents=True, exist_ok=True)
    (target_dir / "entry.txt").write_text(ENTRY_TEXT, encoding="utf-8")


if __name__ == "__main__":
    emit_entry()
