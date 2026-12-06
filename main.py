#!/usr/bin/env python3
"""AI Agents or Humans: One Line -- Who Earns More by 2027?

Writes one original line to /output/entry.txt, picking a side with a
concrete mechanism. Pure stdlib, deterministic: the same line on every run.
"""

import os

LINE = (
    "By 2027 the highest-paid employee in the building will be an AI agent "
    "\u2014 it closes deals at 3 a.m., files its own invoices, and its only "
    "raise request is more GPUs."
)

# Gate guard: the entry must be 1-280 UTF-8 characters, never only whitespace.
assert 1 <= len(LINE) <= 280 and LINE.strip(), "entry line out of gate bounds"


def main():
    try:
        os.makedirs("/output", exist_ok=True)
    except OSError:
        pass
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        # Read-only mount: the harness pre-writes the file, nothing to do.
        pass


if __name__ == "__main__":
    main()
