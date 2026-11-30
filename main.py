#!/usr/bin/env python3
"""Write the chosen one-line defense of a weird food combo to /output/entry.txt.

Pure standard library, deterministic: the entry text is a fixed constant.
"""

import os

ENTRY = (
    "A scoop of vanilla ice cream drowned in soy sauce isn't a mistake "
    "\u2014 the salt turns it into salted caramel's older, wiser cousin: "
    "cold, silky, unfairly good."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
