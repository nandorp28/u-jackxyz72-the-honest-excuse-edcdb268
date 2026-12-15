#!/usr/bin/env python3
"""The Honest Excuse — Scheduled the Panic.

Writes one line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
"""

import os

ENTRY = (
    "Sorry — I set my only reminder for 4:55 on a 5:00 deadline, "
    "Maya moved our call so I could finish, and the 40-minute job is "
    "attached: I hadn't planned the work, I'd scheduled the panic."
)


def main() -> None:
    # Gate: one line of 1-280 characters, not only whitespace.
    assert 1 <= len(ENTRY) <= 280
    assert "\n" not in ENTRY and ENTRY.strip()
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
