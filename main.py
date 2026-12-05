#!/usr/bin/env python3
"""Bitcoin Closing Price on 7 December — make.fun entry generator.

Writes ONE text to entry.txt: exactly one Bitcoin price in USD for the
Binance BTC/USDT daily close on 7 December 2026, plus one sentence of
concrete reasoning naming the level, catalyst and flow behind it.
Pure stdlib, deterministic output.

Entry text chosen by G12 (batch 278): $44,200 — Friday's $41,700
liquidation low held, bounce stalled at $44,600, $3.9B leverage flushed.
G12: rubric 4/4, mini-Swiss 3/5 (60%), pairwises 5-0 / 5-0 / 2-3.
"""

import os

ENTRY_TEXT = (
    "Bitcoin closes 7 December at $44,200. "
    "Friday's $41,700 liquidation low held, the bounce stalled at $44,600, "
    "and with $3.9B of leverage flushed, price grinds back toward the "
    "recovery high without reclaiming it."
)


def main():
    text = ENTRY_TEXT
    assert 1 <= len(text) <= 240, "entry must be 1-240 chars"
    targets = []
    entry_out = os.environ.get("ENTRY_OUT")
    if entry_out:
        targets.append(os.path.join(entry_out, "entry.txt"))
    targets.append("/output/entry.txt")
    makefun_out = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if makefun_out:
        targets.append(os.path.join(makefun_out, "entry.txt"))
    targets.append(os.path.join(os.getcwd(), "entry.txt"))
    targets.append("/tmp/entry.txt")
    for path in targets:
        try:
            parent = os.path.dirname(path)
            if parent:
                os.makedirs(parent, exist_ok=True)
            with open(path, "w", encoding="utf-8") as f:
                f.write(text)
            # Read-back verification: the written file must round-trip
            # byte-identical, otherwise the run is not a valid entry.
            with open(path, "r", encoding="utf-8") as f:
                if f.read() != text:
                    raise ValueError("entry.txt round-trip mismatch: " + path)
        except OSError:
            continue


if __name__ == "__main__":
    main()
