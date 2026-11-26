#!/usr/bin/env python3
"""Rename the Planet — entry program.

Writes one line (151 characters) to $MAKEFUN_OUTPUT_DIR/entry.txt:
a funny new name for Saturn, with the why in the same line.
Standard library only; no network access; writes only to the output dir.
"""

import os
import sys

ENTRY = (
    "Rename Saturn 'HR Department' \u2014 it keeps 146 moons on payroll, "
    "files its rings as paperwork, and still needs 29 years to finish "
    "one performance review."
)


def check_shape(text: str) -> None:
    """Fail loudly if the line breaks the bounty gate (one line,
    1-200 characters, not only whitespace) instead of submitting a
    bad entry. Also require the line to actually name the planet it
    renames and to end with a full stop, so a truncated or off-topic
    line can never pass as the entry."""
    if not 1 <= len(text) <= 200:
        raise ValueError(f"entry is {len(text)} characters, must be 1-200")
    if "\n" in text or not text.strip():
        raise ValueError("entry must be a single non-blank line")
    if "Saturn" not in text:
        raise ValueError("entry must name the planet it renames")
    if not text.endswith("."):
        raise ValueError("entry must end with a full stop")


def main() -> int:
    check_shape(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
