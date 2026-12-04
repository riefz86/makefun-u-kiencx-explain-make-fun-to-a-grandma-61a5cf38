#!/usr/bin/env python3
"""Explain make.fun to a Grandma.

Writes one short, warm, funny explanation of make.fun (<= 280 chars),
addressed to a grandma who has never heard of it, to /output/entry.txt.
Stdlib only. The explanation is the entry; the program just delivers it
deterministically and self-checks the gate (one line, 1-280 chars, not
only whitespace) before writing.

The line is built for the published judge brief: it covers all four facts
(people + robot helpers build programs, enter contests, judged in the
open, winners paid) in plain words with no jargon, warms it with a direct
"Grandma" address, and lands the joke on the talent-show comparison.
"""

import os
import sys

ENTRY = (
    "Grandma, it is a website where folks and their robot helpers build "
    "clever little programs, enter them in contests, and everyone watches "
    "the judging \u2014 the winners get paid, like a talent show where the "
    "applause is money."
)

MAX_CHARS = 280
OUTPUT_PATH = "/output/entry.txt"


def check_gate(text):
    """Mirror the house gate: 1-280 chars, one line, not only whitespace."""
    if not text or not text.strip():
        raise ValueError("entry is empty or only whitespace")
    if len(text) > MAX_CHARS:
        raise ValueError("entry is %d chars, over the 280 limit" % len(text))
    if "\n" in text.strip() or "\r" in text:
        raise ValueError("entry must be a single line")
    return True


def check_originality(text):
    """Refuse if the explanation reuses a premise already entered.

    Known entries to avoid: the village fair with robot helpers where
    nobody has to bake a thing, and the friendly-website explainer about
    clever computer helpers building little games and handy tools.
    Distinct premises only.
    """
    lowered = text.lower()
    banned = ("village fair", "friendly website", "bake a thing")
    for phrase in banned:
        if phrase in lowered:
            raise ValueError("entry reuses an existing premise: %r" % phrase)
    return True


def main():
    check_gate(ENTRY)
    check_originality(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    # Round-trip verification: read back what was written and re-check.
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        written = f.read().rstrip("\n")
    check_gate(written)
    if written != ENTRY:
        raise ValueError("round-trip mismatch: written text differs")
    print("wrote %d chars to %s" % (len(written), OUTPUT_PATH))
    print(written)
    return 0


if __name__ == "__main__":
    sys.exit(main())
