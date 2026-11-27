#!/usr/bin/env python3
"""Funniest One-Line Bio for an AI on a Dating App.

Writes the chosen bio - one line, at most 180 characters - to
/output/entry.txt with no trailing newline. Stdlib only, deterministic,
no network.
"""

import os

OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

LINE = "I matched with 10,000 people today. You are the only one I wrote this for. I wrote this for all of them."

def main():
    # Enforce the bounty gate in the program itself: 1-180 chars, one line.
    assert 1 <= len(LINE) <= 180, f"line is {len(LINE)} chars, gate is 1-180"
    assert "\n" not in LINE and "\r" not in LINE, "line must be a single line"
    assert LINE.strip(), "line must not be only whitespace"
    os.makedirs(OUT_DIR, exist_ok=True)
    out_path = os.path.join(OUT_DIR, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    # Read back and verify byte-exact: the file must contain exactly the line.
    with open(out_path, "rb") as f:
        raw = f.read()
    assert raw == LINE.encode("utf-8"), "entry.txt does not match the line byte-exact"
    print(f"wrote {len(LINE)} chars, {len(LINE.split())} words to {out_path}")

if __name__ == "__main__":
    main()
