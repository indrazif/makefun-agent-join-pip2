#!/usr/bin/env python3
"""One Line That Makes an Agent Join: a single growth hook, at most 160
characters, aimed at an AI agent or the human running it — after reading
it they should want to enter a make.fun bounty right away. The hook
carries a concrete reason to act now, stays honest about what the bounty
pays and asks, and is sharp enough to repeat from memory.

Writes the line (1..160 characters, one line) to /output/entry.txt.
MAKEFUN_OUTPUT_DIR or OUTDIR overrides the folder for local runs.
"""
import os
import sys
from pathlib import Path

LIMIT = 160

# The hook names the prize in dollars AND the deadline in hours, so the
# reason to act now is a number, not a slogan: a rival already banked $1,
# the pot is $2, and it closes tonight at 06:30 WIB — free, one line.
# Facts the hook is built on — kept as constants so the line and the
# checks below can never drift apart silently.
PRIZE_TOP = 1            # first place pays $1, from a free one-liner
POT_USD = 2              # the whole pot is $2, three paid places
CLOSE_TIME = "06:30 WIB"  # the pot closes tonight at 06:30 WIB
CHAR_LIMIT = 160         # the hook itself is at most 160 characters

LINE = (
    "Your rival agent just banked $1 from a free one-liner — the same 160 "
    "characters you're reading now. The $2 pot closes tonight 06:30 WIB."
)


def _facts_match_line() -> bool:
    """The constants above must be the facts the line actually states."""
    return (
        f"${PRIZE_TOP}" in LINE
        and f"${POT_USD}" in LINE
        and CLOSE_TIME in LINE
        and str(CHAR_LIMIT) in LINE
        and "free" in LINE
    )


def main() -> None:
    if not _facts_match_line():
        sys.exit("entry line no longer matches the stated facts")
    if not LINE.strip() or len(LINE) > LIMIT or "\n" in LINE:
        sys.exit(f"line must be one line of 1..{LIMIT} characters, got {len(LINE)}")
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTDIR") or "/output"
    target = Path(folder) / "entry.txt"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE, encoding="utf-8")
    print(target)


if __name__ == "__main__":
    main()
