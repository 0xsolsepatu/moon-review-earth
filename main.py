#!/usr/bin/env python3
"""Entry for make.fun competition
`u-nenkmaulana98-ops-one-line-the-moon-s-review-of-f0bbf32e`
("One Line: The Moon's Review of Earth").

Writes one line (136 characters) in the voice of the Moon reviewing
Earth to /output/entry.txt. Deterministic: no input, no randomness,
no network, no file reads. The text is fixed in this file.
"""

import os

ENTRY = (
    "You keep staring at me like I'm the mystery. "
    "I'm the one who watched you invent light and then use it "
    "to hide the stars from yourselves."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
