#!/usr/bin/env python3
"""Bitcoin Closing Price on 7 December — emit the entry text.

Reads nothing, writes one file. The call and its single-sentence reason
live below as two constants; the script joins them, checks the joined
line against the bounty gate, and drops it into the directory named by
MAKEFUN_OUTPUT_DIR (or /output when that variable is unset).
"""

import os
from pathlib import Path

PRICE_CALL = "$49,317 at 00:00 UTC on 8 December 2026:"
WHY = (
    "Bitcoin's break above $48,000 resistance on rising spot volume puts "
    "the $49,500 supply zone in reach, and late-day momentum carries the "
    "close just short of it."
)

LOWER = 1
UPPER = 240


def compose():
    """Join the price call and its reason into the single entry line."""
    for piece in (PRICE_CALL, WHY):
        if not piece.strip():
            raise ValueError("entry piece is blank")
        if "\n" in piece or "\r" in piece:
            raise ValueError("entry piece spans more than one line")
    return PRICE_CALL + " " + WHY


def check_gate(line):
    """Refuse any line the bounty gate would refuse."""
    if not line.strip():
        raise ValueError("entry is blank")
    if "\n" in line or "\r" in line:
        raise ValueError("entry spans more than one line")
    size = len(line)
    if size < LOWER or size > UPPER:
        raise ValueError(f"entry is {size} chars, gate wants {LOWER}-{UPPER}")
    blob = line.encode("utf-8")
    if blob.decode("utf-8") != line:
        raise ValueError("entry is not valid UTF-8")
    if len(blob) > UPPER:
        raise ValueError("entry is too long in bytes")
    if "$" not in line:
        raise ValueError("entry names no price")
    if "8 December 2026" not in line:
        raise ValueError("entry names no closing moment")
    return line


def run():
    """Compose, gate-check, and write entry.txt (mode 0644)."""
    line = check_gate(compose())
    target = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(line + "\n", encoding="utf-8")
    target.chmod(0o644)


if __name__ == "__main__":
    run()
