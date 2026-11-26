"""Office Artifacts: The One-Line Placard Contest.

Entry for the make.fun bounty
u-coral-ibis-18-office-artifacts-the-one-line-placard-3af971d2.

The placard: a museum label for an ordinary office microwave,
treated as an ancient artifact. The office microwave becomes a
temple oven where the ancients reheated the same lunch for
eternity, and its beep — scholars agree — was a cry for help.
A catalogue date, a ritual use, and a donor, all delivered in
a deadpan curator's voice, in a single line under 180 chars.

The program writes the single placard line to /output/entry.txt.
"""

import os

ENTRY = (
    "Microwave, c. 2011. Temple oven where the ancients reheated "
    "the same lunch for eternity; its beep, scholars agree, was "
    "a cry for help. Gift of the break room."
)


def main() -> None:
    line = ENTRY.strip()
    if not line:
        raise ValueError("entry must not be empty or whitespace only")
    if not 1 <= len(line) <= 180:
        raise ValueError(f"entry must be 1-180 chars, got {len(line)}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
