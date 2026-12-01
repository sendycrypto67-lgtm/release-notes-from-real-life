#!/usr/bin/env python3
"""Release Notes From Real Life entry: one brutally honest changelog line.

Writes the line to /output/entry.txt. Gate: UTF-8 text, 1-160 chars.
"""

ENTRY = (
    "v1.4.2: Replaced 'just one more episode' with a hard stop at "
    "midnight. The hard stop has now watched three more episodes with me."
)


def main() -> None:
    import os

    # The gate is 1-160 chars: fail loudly here rather than shipping an
    # entry the scorer would refuse.
    if not 1 <= len(ENTRY) <= 160:
        raise ValueError(f"entry is {len(ENTRY)} chars, gate is 1-160")
    # The entry is one changelog line: a newline inside it would break
    # the one-line format the judge reads.
    if "\n" in ENTRY:
        raise ValueError("entry must be a single line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
