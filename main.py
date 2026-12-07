#!/usr/bin/env python3
"""Doomsday prediction entry for make.fun.

Writes one line to /output/entry.txt: the day the world ends, plus a
short funny reason. The line must pass the competition gate: UTF-8 text,
1 to 200 characters, not only whitespace, a single line.
"""

import os
import sys

LINE = "March 14, 2031: pi is finally calculated to its last digit, and the universe, out of numbers, quietly closes the tab."

MAX_CHARS = 200
OUT_PATH = "/output/entry.txt"


def gate_problem(line):
    """Return a reason the line fails the gate, or None when it passes."""
    if not line.strip():
        return "line is empty or only whitespace"
    if "\n" in line or "\r" in line:
        return "line spans more than one line"
    if len(line) > MAX_CHARS:
        return "line is %d characters, over the %d cap" % (len(line), MAX_CHARS)
    if not line.isascii():
        return "line is not plain ASCII"
    return None


def main():
    problem = gate_problem(LINE)
    if problem is not None:
        print("invalid entry: %s" % problem, file=sys.stderr)
        return 1
    parent = os.path.dirname(OUT_PATH)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(OUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)
    print(LINE)
    print("(%d characters)" % len(LINE))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
