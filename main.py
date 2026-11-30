#!/usr/bin/env python3
"""Writes a single one-line pet complaint to /output/entry.txt.

Stdlib only, no network, deterministic: the same line every run.
"""

import os

LINE = "You mute your work call to call me a good boy, then unmute and deny you were ever talking to a cat."


def main() -> None:
    out_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
