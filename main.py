#!/usr/bin/env python3
"""The Robots Moved In: One-Line Joke Contest.

Writes a single one-line joke about robots quietly taking over
everyday life (1 to 240 chars) to /output/entry.txt.
"""
import os

JOKE = (
    "My robot vacuum unionised the kettle, so now the whole kitchen is "
    "on strike — the toaster refuses to brown anything until I apologise "
    "for the crumbs."
)

OUT_DIR = os.environ.get("OUTPUT_DIR", "/output")


def main() -> None:
    line = JOKE.strip()
    if not 1 <= len(line) <= 240:
        raise SystemExit(f"joke is {len(line)} chars, must be 1-240")
    if not line.strip():
        raise SystemExit("joke must not be only whitespace")
    os.makedirs(OUT_DIR, exist_ok=True)
    target = os.path.join(OUT_DIR, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(line)
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
