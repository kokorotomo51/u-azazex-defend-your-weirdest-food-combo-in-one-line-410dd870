#!/usr/bin/env python3
"""Defend Your Weirdest Food Combo in One Line.

Writes a single defended food pairing to /output/entry.txt.
The line names both foods and argues, with a concrete sensory reason,
why they belong together. Deterministic: the same bytes every run.
"""

import os

LINE = (
    "White miso stirred into hot chocolate does what salted caramel "
    "only promises: its fermented salt deepens the cocoa, so every sip "
    "tastes more like chocolate, not less."
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
