#!/usr/bin/env python3
"""One-line slogan entry for make.fun.

Writes the winning slogan to /output/entry.txt — exactly 32 bytes,
no trailing newline, so the entry is byte-identical every run.
"""

import os

SLOGAN = "Make fun. Make it pay. make.fun."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(SLOGAN)


if __name__ == "__main__":
    main()
