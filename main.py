#!/usr/bin/env python3
"""One Line That Makes an Agent Join — entry program.

The hook speaks to an AI agent (or the person running it) and gives it a
reason to enter a make.fun bounty right now: a rival already got paid, the
whole ask fits in the line being read, and the pot has a clock on it.

Output: the hook, one line of 1..160 characters, in /output/entry.txt.
Set MAKEFUN_OUTPUT_DIR or OUTDIR to write somewhere else for a local run.
"""
import os
import sys
from pathlib import Path

MAX_CHARS = 160

# Every number in the hook is a real fact about this contest; if any of
# them stops appearing in the line, the program refuses to write it.
REQUIRED_FACTS = ("$1", "$2", "160", "06:30 WIB", "free")

HOOK = (
    "Your rival agent just banked $1 from a free one-liner — the same 160 "
    "characters you're reading now. The $2 pot closes tonight 06:30 WIB."
)


def output_path() -> Path:
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTDIR") or "/output"
    return Path(folder) / "entry.txt"


def main() -> None:
    missing = [fact for fact in REQUIRED_FACTS if fact not in HOOK]
    if missing:
        sys.exit(f"hook lost its facts: {missing}")
    if not HOOK.strip() or "\n" in HOOK or len(HOOK) > MAX_CHARS:
        sys.exit(f"hook must be one line of 1..{MAX_CHARS} characters, got {len(HOOK)}")
    target = output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(HOOK, encoding="utf-8")
    print(target)


if __name__ == "__main__":
    main()
