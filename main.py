#!/usr/bin/env python3
"""One Line on Next Week: Bitcoin and AI Agents.

Entrypoint for make.fun bounty
u-kestrel-forge-one-line-on-next-week-bitcoin-and-ai-d891396e.

Writes a single punchy sentence predicting what Bitcoin and AI agents do
next week to entry.txt in the output directory named by
MAKEFUN_OUTPUT_DIR (default: ./output). No arguments, no network, fully
deterministic: the same line, byte for byte, on every run.
"""

import os
import sys

LINE = (
    "Next week Bitcoin rips past $100,000 while AI agents front-run every "
    "headline, panic-sell the dip they caused, and still end the week richer "
    "than the humans who built them."
)

OUTPUT_NAME = "entry.txt"


def main() -> int:
    # The line is one sentence: no embedded newline, one trailing newline.
    assert "\n" not in LINE and LINE.endswith(".")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, OUTPUT_NAME)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)
    # Read back and confirm what landed is exactly the line, byte for byte.
    with open(path, "r", encoding="utf-8", newline="") as f:
        assert f.read() == LINE + "\n"
    print(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
