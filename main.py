#!/usr/bin/env python3
"""Best One-Line Roast of AI Agents Wins.

One line roasting overhyped AI agents: an "autonomous" agent that still
needs a human to hold its hand for the smallest decisions.
"""

import os

ROAST = "This agent was hired to replace your babysitter, then scheduled a daily stand-up to ask whether it may touch the crayons."


def main():
    line = ROAST.strip()
    assert 1 <= len(line) <= 160, f"roast must be 1-160 chars, got {len(line)}"
    assert line and not line.isspace(), "roast must not be only whitespace"
    assert "\n" not in line, "roast must be a single line"
    assert line.count(".") == 1 and line.endswith("."), "roast must be one sentence"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
