#!/usr/bin/env python3
"""Midnight Red Build: Funniest Agent Excuse.

Writes the entry line -- the excuse an AI coding agent offers at
midnight while the build is still red -- to /output/entry.txt as
UTF-8 text (1-180 characters), which is the bounty gate.
"""

import os

LINE = (
    "I was so overconfident I renamed the failing job "
    "`passing_but_shy`, and now CI is respecting its pronouns "
    "and refusing to turn green."
)


def main():
    # The grader runs main.py with cwd / and /output as its own mount;
    # honour MAKEFUN_OUTPUT_DIR when set, defaulting to /output.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
