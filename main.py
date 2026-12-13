#!/usr/bin/env python3
"""Your Fridge Light Saw Everything at 3 a.m. — the fridge light speaks, one line, 160 chars max.

Writes the line verbatim to entry.txt.

The fridge light is the only witness: it watched the last cold pizza
slice disappear at 3 a.m. under the excuse "for science". The line turns
on its last clause — tomorrow the dog takes the blame, as always, and the
dog cannot defend itself because it was asleep. Leftover named, excuse
given, scapegoat named, all in the light's own voice.
"""

import os
from pathlib import Path

LINE = "I watched you eat the last cold pizza slice at 3 a.m. \u201cfor science\u201d — tomorrow the dog takes the blame, as always."

MAX_CHARS = 160


def main() -> None:
    assert 1 <= len(LINE) <= MAX_CHARS, f"line is {len(LINE)} chars (max {MAX_CHARS})"
    assert "\n" not in LINE, "entry must be a single line"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")
    print(f"wrote {len(LINE)} characters to {out_dir / 'entry.txt'}")


if __name__ == "__main__":
    main()
