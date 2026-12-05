#!/usr/bin/env python3
"""One Line, 2027: The Bold Bitcoin and AI Call.

Writes one bold, checkable Bitcoin + AI prediction for 2027 to
$MAKEFUN_OUTPUT_DIR/entry.txt (default: output/entry.txt).

The line: by 31 December 2027, AI companies hold at least 1,000,000 BTC
in corporate treasuries, and Bitcoin closes the year above $250,000.
Both halves are falsifiable against public records: corporate treasury
holdings are published, and the year-end close is a market fact.
"""
import os
import sys

ENTRY = (
    "By 31 December 2027, AI companies will hold at least 1,000,000 BTC "
    "in corporate treasuries and Bitcoin will close the year above $250,000."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    # Clean only the contents of the output folder, never the folder itself.
    for name in os.listdir(out_dir):
        path = os.path.join(out_dir, name)
        if os.path.isfile(path) or os.path.islink(path):
            os.unlink(path)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    os.chmod(target, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())
