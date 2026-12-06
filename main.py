#!/usr/bin/env python3
"""Best One-Line Roast of AI Agents Wins.

Writes a single-sentence roast of overhyped AI agents to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt when set). Pure stdlib, no network,
deterministic: the same line every run.
"""

import os

ROAST = (
    "Your fully autonomous AI agent works while you sleep — drafting "
    "the permission requests you'll wake up to approve."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ROAST)


if __name__ == "__main__":
    main()
