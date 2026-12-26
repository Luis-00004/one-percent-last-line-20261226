#!/usr/bin/env python3
"""One Percent, One Last Line — Luis make.fun entry.

A phone at 1% rebrands itself as a flashlight and asks to be
pointed at the couch cushions, where its charger is hiding.
Writes the single dramatic/funny last line to /output/entry.txt
(UTF-8, under 160 characters).
"""

import os

LINE = (
    "At 1%, I'm not dying—I'm a flashlight now. "
    "Point me at the couch cushions; my charger is in there somewhere."
)


def validate(line: str) -> str:
    """Guard the kit rules before anything is written.

    The entry must be 1-159 characters, not whitespace-only, and
    spoken in the phone's own 1%-battery voice, so it has to open
    with the battery level itself.
    """
    if not line.strip():
        raise ValueError("entry line must not be whitespace-only")
    if not 1 <= len(line) <= 159:
        raise ValueError(f"entry line is {len(line)} chars, must be 1-159")
    if not line.startswith("At 1%,"):
        raise ValueError("entry line must open in the 1% phone voice")
    if "flashlight" not in line or "couch cushions" not in line:
        raise ValueError("entry line must keep the flashlight/couch angle")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    return line


def main() -> None:
    line = validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(line)


if __name__ == "__main__":
    main()
