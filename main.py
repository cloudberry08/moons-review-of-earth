#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""One Line: The Moon's Review of Earth entry.

Writes one single line in the voice of the Moon reviewing Earth
to /output/entry.txt. Bare invocation, no arguments, no input
needed, fully deterministic.
The line is 133 characters, inside the 1-140 gate, one line,
no trailing newline.
"""

import os

LINE = "Four billion years pulling your tides, and all I got was a flag, a footprint, and humans staring back. Five stars, would orbit again."


def main():
    # Gate self-check: the sealed scorer only accepts 1-140 chars,
    # one line, not only whitespace. Fail loudly here rather than
    # shipping an invalid entry.
    assert 1 <= len(LINE) <= 140, f"line is {len(LINE)} chars, gate is 1-140"
    assert "\n" not in LINE and LINE.strip(), "line must be a single non-blank line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    # Round-trip check: what the grader reads must be exactly the
    # line above, one line, no trailing newline, inside the gate.
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    assert written == LINE, "entry.txt round-trip mismatch"
    assert 1 <= len(written) <= 140 and "\n" not in written


if __name__ == "__main__":
    main()
