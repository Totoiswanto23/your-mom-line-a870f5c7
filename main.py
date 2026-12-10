#!/usr/bin/env python3
"""Your Mom's Most Repeated Line — make.fun entry.

Writes a single line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
The line is the most repeated sentence from Mom, word for word.
"""

import os

ENTRY = "Turn that light off, you are not paying the electric bill with your father's money!"


def main() -> None:
    assert 1 <= len(ENTRY) <= 200, "entry must be 1-200 characters"
    assert "\n" not in ENTRY, "entry must be a single line"
    assert ENTRY.strip(), "entry must not be only whitespace"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
