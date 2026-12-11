#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Restart Required to Update: The Honest One-Line Popup.

Writes the single brutally honest restart popup line to /output/entry.txt
(and echoes it to stdout for local testing).
"""

import os

ENTRY = (
    "Restart required to install updates: '5 minutes' means 47, "
    "your 40 unsaved tabs will restore as 39 login screens, and "
    "'Remind me tomorrow' means in 10 minutes. "
    "[Restart now] [Lie to me later]"
)


def main() -> None:
    if not (1 <= len(ENTRY) <= 199):
        raise ValueError(f"entry length {len(ENTRY)} outside 1-199 characters")
    if not ENTRY.strip() or "\n" in ENTRY:
        raise ValueError("entry must be one non-blank line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
