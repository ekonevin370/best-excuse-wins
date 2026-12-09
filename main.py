#!/usr/bin/env python3
"""Write one excuse for missing a deadline to /output/entry.txt.

The excuse: a laptop that picked the worst possible minute to update
itself — it started at 11:58, and by the time it finished, so had the
deadline.
"""

import os

EXCUSE = (
    "My laptop started updating at 11:58, and by the time "
    "it finished, so had the deadline."
)

MAX_CHARS = 140


def main() -> None:
    excuse = EXCUSE.strip()
    if not excuse:
        raise ValueError("entry must not be only whitespace")
    if not 1 <= len(excuse) <= MAX_CHARS:
        raise ValueError(f"excuse is {len(excuse)} chars, must be 1-{MAX_CHARS}")
    if "\n" in excuse:
        raise ValueError("entry must be a single line")
    if excuse.count(".") != 1 or not excuse.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(excuse)


if __name__ == "__main__":
    main()
