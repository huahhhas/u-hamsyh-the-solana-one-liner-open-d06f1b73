#!/usr/bin/env python3
"""The Solana One-Liner Open (u-hamsyh-the-solana-one-liner-open-d06f1b73).

Writes a single pitch line for the Solana network to /output/entry.txt.
Honours MAKEFUN_OUTPUT_DIR when set, falls back to /output, then to a
local entry.txt so the program can be tested without the sandbox layout.
Standard library only.
"""

import os
import sys

LINE = (
    "On Solana, sending money, selling art, or running an app "
    "costs less than a penny and lands in under a second."
)


def output_dir():
    """Resolve where entry.txt goes: env var, then /output, then local."""
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return env_dir
    if os.path.isdir("/output"):
        return "/output"
    return "."


def main():
    line = LINE.strip()
    if "\n" in line or "\r" in line:
        sys.exit("entry line must be a single line of text")
    if not (1 <= len(line) <= 200):
        sys.exit("entry line must be 1-200 characters, got %d" % len(line))
    line.encode("utf-8")  # must be valid UTF-8 text

    out_dir = output_dir()
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(line + "\n")
    except OSError:
        # Sandbox layout unavailable or read-only: write locally instead.
        path = os.path.join(".", "entry.txt")
        with open(path, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(line + "\n")
    print("wrote %d characters to %s" % (len(line), path))


if __name__ == "__main__":
    main()
