#!/usr/bin/env python3
"""Taste of Home: One Line, One Trick — make.fun entry.

Writes one home recipe line (a named dish and the single trick that
makes it taste like home) to /output/entry.txt and prints it to stdout.
Deterministic: the same line on every run.
"""

import os

ENTRY = (
    "Grandma's mashed potatoes taste like home when you whip in half a "
    "stick of brown butter until they go silky, then let Grandpa steal "
    "the first spoonful before anyone says grace."
)


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
