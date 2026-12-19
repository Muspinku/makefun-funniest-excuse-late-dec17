#!/usr/bin/env python3
"""Twenty-seven minutes, one fridge handcuff, eleven fruit snacks.

The excuse proves its own lateness: handcuffed at 8:07, released at
8:34 after a toddler negotiated the ransom down to fruit snacks.
139 characters, one under the gate. This runner guards the length
and the timestamps, then writes the line out.
"""

import os
import sys
from pathlib import Path

LINE = (
    "Sorry I'm late: my toddler handcuffed me to the fridge at 8:07, "
    "hid key in his sock, and negotiated my release for 11 fruit "
    "snacks at 8:34."
)


def guard(line: str) -> None:
    if not 1 <= len(line) <= 140:
        raise SystemExit(f"line is {len(line)} chars, outside the 1-140 gate")
    if "\n" in line:
        raise SystemExit("the excuse must be one line")
    if "11 fruit snacks" not in line:
        raise SystemExit("the ransom must stay exactly eleven fruit snacks")


def minutes_late(line: str) -> int:
    start = line.index("8:07")
    end = line.index("8:34")
    if end < start:
        raise SystemExit("release must come after the handcuffing")
    return 34 - 7


def main() -> int:
    guard(LINE)
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(LINE + "\n", encoding="utf-8")
    print(f"wrote {target} ({len(LINE)} chars, {minutes_late(LINE)} minutes late)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
