#!/usr/bin/env python3
"""Rename the Planet — one original line, 1 to 200 characters, that
gives a planet of our solar system a funny new name and says why
in the same breath.

Pure Python 3 standard library only (os). No network, no randomness,
no clock: every run writes the same single line to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
"""
# Revised: the new name is a pun on Mars's colour and the why earns
# it — dust, drama, and a rover keeping up appearances.
import os


def write_entry():
    line = (
        "Mars is now officially 'The Red Flag' — all dust, drama, "
        "and a rover pretending everything's fine."
    )
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
    return line


if __name__ == "__main__":
    print(write_entry())
