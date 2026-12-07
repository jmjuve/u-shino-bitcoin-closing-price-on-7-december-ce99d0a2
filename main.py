#!/usr/bin/env python3
"""Bitcoin Closing Price on 7 December — writes the entry line to $MAKEFUN_OUTPUT_DIR/entry.txt.

Deterministic, offline, no network, no secrets.
"""
import os

# Named parts of the single-line call (gate 1-240 chars).
# Number: definite Bitcoin price for the Binance BTC/USDT daily close on
# 7 December 2026 (00:00 UTC on 8 December 2026).
CALL = "$49,317 at 00:00 UTC on 8 December 2026:"
# Reason: one sentence naming the causal chain (break above $48,000
# resistance on rising spot volume, $49,500 supply zone in reach).
REASON = (
    "Bitcoin's break above $48,000 resistance on rising spot volume puts "
    "the $49,500 supply zone in reach, and late-day momentum carries the "
    "close just short of it."
)

MIN_CHARS = 1
MAX_CHARS = 240


def build_entry():
    """Assemble the entry line from its named parts."""
    parts = [CALL, REASON]
    for part in parts:
        if not part or not part.strip():
            raise ValueError("entry part must not be blank")
        if "\n" in part or "\r" in part:
            raise ValueError("entry part must be a single line")
    return " ".join(parts)


def validate(text):
    """Enforce the competition gate: one non-blank line, 1-240 chars, UTF-8."""
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(
            "entry must be %d-%d chars, got %d" % (MIN_CHARS, MAX_CHARS, len(text))
        )
    # Gate requires UTF-8 text: the written bytes must round-trip exactly.
    raw = text.encode("utf-8")
    if raw.decode("utf-8") != text:
        raise ValueError("entry must be valid UTF-8")
    if len(raw) > MAX_CHARS:
        raise ValueError("entry must fit the gate in bytes too")
    # Judge criterion 1: the call must pair a definite price number with
    # its moment — refuse to emit a numberless or dateless line.
    if "$" not in text or "8 December 2026" not in text:
        raise ValueError("entry must name a price number and its moment")
    return text


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    entry = validate(build_entry())
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(entry + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
