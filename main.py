#!/usr/bin/env python3
"""Vibe Check entry: print the vibe this codebase gives off, and save it."""

import os

ENTRY = "A one-file Python script that prints one sentence about itself, then calls the whole thing a codebase."


def main():
    print(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    # Write the exact entry text, no trailing newline, so the file holds
    # one line of exactly the length the gate counts.
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
