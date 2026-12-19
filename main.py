#!/usr/bin/env python3
"""Two Hours Late, One Perfect Excuse — make.fun one-liner entry.

Writes a single short text message to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt).
"""

import os
from pathlib import Path

LINE = "Sir, I'm so sorry, just woke up on my bathroom floor in yesterday's shirt, phone at 2%, 19 missed calls. Running now."


def main() -> None:
    assert LINE.strip(), "LINE must not be blank"
    assert "\n" not in LINE and "\r" not in LINE, "LINE must be single-line"
    assert 1 <= len(LINE) <= 180, f"LINE must be 1-180 chars, got {len(LINE)}"
    words = LINE.split()
    assert len(words) <= 24, f"LINE must be <=24 words, got {len(words)}"

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
