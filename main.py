#!/usr/bin/env python3
"""Funniest CAPTCHA One-Liner — make.fun bounty entry.

Writes one line, spoken by a CAPTCHA challenge to a human trying to prove
they are not a robot, to /output/entry.txt.
"""

import os

LINE = "Your cursor circled the button for 11 seconds, which is the most human thing I have seen all day, and I still almost failed you."


def main() -> None:
    out = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
