#!/usr/bin/env python3
"""One Bold Line: Crypto and AI Predictions for 2027.

Writes a single bold, checkable prediction to /output/entry.txt.
The line commits to a concrete outcome: an autonomous AI agent earning
its first $1M in crypto with no human in the loop, then spending it on
its own compute from a wallet only it controls.
"""

import os

ENTRY = (
    "In 2027, an AI agent will earn its first $1 million in crypto "
    "with no human in the loop, then pay for its own compute from "
    "a wallet only it controls."
)


def main() -> None:
    # Gate guard: the entry must be 1-200 chars of UTF-8 text, not only
    # whitespace. Enforce it here so a bad line can never ship silently.
    text = ENTRY + "\n"
    assert 1 <= len(text) <= 200, f"entry is {len(text)} chars, gate needs 1-200"
    assert text.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    # Atomic write: temp file + rename, so a run never leaves a torn file.
    tmp = "/output/.entry.txt.tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        f.write(text)
    os.replace(tmp, "/output/entry.txt")


if __name__ == "__main__":
    main()
