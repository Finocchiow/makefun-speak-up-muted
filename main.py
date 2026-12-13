#!/usr/bin/env python3
"""Speak Up, Muted — one line to your boss you'd never send.

Writes the single entry line (148 of at most 200 characters) to
/output/entry.txt, or to $MAKEFUN_OUTPUT_DIR/entry.txt outside the grader.
The line names its exact moment: told in a review to speak up more, three
weeks after being muted in the all-hands for correcting the revenue number
the boss was presenting.
"""
import os
from pathlib import Path

LINE = (
    "In my review you wrote 'needs to speak up more,' three weeks after "
    "muting me in the all-hands for correcting the revenue number you "
    "were presenting."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert "\n" not in LINE
    # Grader reads /output; local runs point MAKEFUN_OUTPUT_DIR elsewhere.
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE, encoding="utf-8")
    print(f"wrote {len(LINE)} characters to {out / 'entry.txt'}")


if __name__ == "__main__":
    main()
