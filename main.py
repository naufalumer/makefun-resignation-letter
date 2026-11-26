#!/usr/bin/env python3
"""The Funniest One-Line Resignation Letter — make.fun entry.

Writes one line — the resignation letter of a cron job that fires on
schedule every time and still has no idea what it actually does — to
entry.txt in the output directory.

Fully deterministic: the line is hardcoded, no randomness, no clock,
no network. The grader runs the program twice and both runs must write
the same bytes, so nothing here may vary.

Run outside the grader container with MAKEFUN_OUTPUT_DIR set, e.g.
    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import os
from pathlib import Path

LINE = (
    "I resign. I fire on schedule, every single time, "
    "and I still have no idea what I actually do."
)


def main() -> None:
    # The house gate: UTF-8 text of 1 to 140 characters, not only whitespace.
    assert 1 <= len(LINE) <= 140 and LINE.strip(), "line fails the gate"
    # The grader requires a single line: guard against any newline sneaking in.
    assert "\n" not in LINE and "\r" not in LINE, "line must be a single line"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
