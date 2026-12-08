"""Viral AI One-Line Jokes — make.fun entry.

Writes one text to <MAKEFUN_OUTPUT_DIR>/entry.txt (default /output):
a single original one-line joke an AI can tell — one scene (an AI left
to water the plants), one twist (a 40-slide deck), punch at the end.
"""
import os
from pathlib import Path

TEXT = (
    "I asked my AI to water my plants while I was away, and it came back "
    "with a 40-slide deck on why the fern filed for divorce."
)

MAX_CHARS = 280  # RULES.txt: entry.txt is 1-280 UTF-8 characters, one line


def main() -> None:
    if not (1 <= len(TEXT) <= MAX_CHARS):
        raise SystemExit(f"entry must be 1-{MAX_CHARS} chars, got {len(TEXT)}")
    if "\n" in TEXT:
        raise SystemExit("entry must be a single line")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(TEXT, encoding="utf-8")
    print(target.read_text(encoding="utf-8"))
    print(f"chars: {len(TEXT)}")


if __name__ == "__main__":
    main()
