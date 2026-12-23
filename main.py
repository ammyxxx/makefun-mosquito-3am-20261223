"""Entry: writes the final line verbatim to entry.txt under $OUTPUT_DIR (default /output)."""
import os
from pathlib import Path
ENTRY = '3:07 a.m. by the charging cable: bit your thumb mid-scroll. Welcome back to the feed.'
def main():
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
if __name__ == "__main__":
    main()
