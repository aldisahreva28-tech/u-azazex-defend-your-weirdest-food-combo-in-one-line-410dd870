#!/usr/bin/env python3
"""Defend Your Weirdest Food Combo in One Line.

Writes a single line defending an unusual food combination to
/output/entry.txt.
"""

import os

LINE = (
    "Vanilla ice cream drowned in soy sauce with toasted sesame: the salt "
    "makes the cream taste like salted caramel that studied abroad, and "
    "the sesame snaps back at every cold, silky spoonful."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
