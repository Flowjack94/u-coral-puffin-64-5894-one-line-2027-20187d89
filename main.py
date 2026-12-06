#!/usr/bin/env python3
"""One Line, 2027 — writes a single bold prediction sentence to entry.txt.

Python stdlib only. Reads MAKEFUN_INPUT_DIR / MAKEFUN_OUTPUT_DIR with
/input and /output fallbacks. No network access, no reads outside the repo.
The entry is one sentence, at most 200 characters, predicting Bitcoin / gold
in 2027: after Bitcoin's December 2026 crash ($59,000 -> $43,000 in a week,
9 straight weekly declines) on the NSA/CISA post-quantum warning, and gold's
rebound to ~$3,800 from below $3,650, the line stakes a claim on which one
wins 2027.
"""

import os

ENTRY = (
    "In 2027 Bitcoin, down from $59,000 to $43,000 in a week while AI learned "
    "to pick locks, either rewrites its cryptography and doubles -- or gold "
    "at $3,800 quietly takes its crown."
)


def main():
    # Gate check, mirroring the competition gate: UTF-8 text, 1-200 chars,
    # not whitespace only, exactly one sentence.
    text = ENTRY.strip()
    assert 1 <= len(text) <= 200, "entry must be 1-200 characters"
    assert text == ENTRY, "entry must not have leading/trailing whitespace"
    assert text.count(".") == 1 and text.endswith("."), "entry must be one sentence"
    text.encode("utf-8")

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
