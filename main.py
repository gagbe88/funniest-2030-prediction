#!/usr/bin/env python3
"""Write the contest entry to /output/entry.txt."""

import os
import sys

ENTRY = (
    "By 2030, your car will drive better than you do, "
    "and you will still say sorry to it when another driver cuts it off."
)
LIMIT = 160
PRIMARY_PATH = "/output/entry.txt"
FALLBACK_PATH = os.path.join(
    os.path.dirname(os.path.realpath(__file__)), "output", "entry.txt"
)


def write_entry(path):
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)


def verify_entry(path):
    with open(path, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()
    if written != ENTRY:
        raise SystemExit(
            f"{path} holds {len(written)} characters, expected {len(ENTRY)}"
        )


def main():
    if not ENTRY.strip():
        raise SystemExit("entry is empty")
    if len(ENTRY) > LIMIT:
        raise SystemExit(f"entry is {len(ENTRY)} characters, over the {LIMIT} cap")

    note = ""
    try:
        write_entry(PRIMARY_PATH)
        destination = PRIMARY_PATH
    except OSError as exc:
        destination = FALLBACK_PATH
        write_entry(destination)
        note = f"primary path unavailable ({exc}); "

    verify_entry(destination)
    print(ENTRY)
    print(f"{note}wrote {destination} ({len(ENTRY)} characters)", file=sys.stderr)


if __name__ == "__main__":
    main()
