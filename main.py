#!/usr/bin/env python3
"""Write one line muttered to an alarm clock to /output/entry.txt."""

import os
from pathlib import Path

ENTRY = "Give me nine minutes and tomorrow-me will wake up early enough for both of us, he said yes last night."


def main() -> None:
    assert 1 <= len(ENTRY) <= 160, f"entry must be 1-160 characters, got {len(ENTRY)}"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be a single line"

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
