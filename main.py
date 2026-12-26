#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Write the one line said to the alarm clock to entry.txt.

The line won the blind tournament in TOURNAMENT.md on snooze math:
nine minutes reframed as discipline because five twice would be ten.
It was then revised to open with the muttered bargain itself ("Nine
more.") so the plea to the clock lands before the arithmetic, and to
end on the deadpan refusal to do math before coffee. Standard library
only, fully offline.
"""

import os
import re
from pathlib import Path

ENTRY = (
    "Nine more. Five twice is ten, so this is discipline; "
    "don't make me do math before coffee."
)

MAX_CHARS = 160
# Stage directions hide in brackets, asterisks, or underscores; a line
# muttered half asleep carries none of them.
_STAGE_DIRECTION = re.compile(r"[\[\](){}*_<>\u2014\u2013]")
_LINK_OR_HANDLE = re.compile(r"https?://|www\.|@\w", re.IGNORECASE)


def validate(entry: str) -> None:
    """Enforce the bounty gate and format rules before writing."""
    if entry != entry.strip() or "\n" in entry or "\r" in entry or "  " in entry:
        raise ValueError("entry must be one tidy line, no stray whitespace")
    if not 1 <= len(entry) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} characters, got {len(entry)}")
    if _STAGE_DIRECTION.search(entry):
        raise ValueError("entry must carry no stage directions")
    if _LINK_OR_HANDLE.search(entry):
        raise ValueError("entry must carry no links or account names")


def output_path() -> Path:
    """Resolve the output file, honouring the harness env vars."""
    output_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    return Path(output_dir) / "entry.txt"


def main() -> None:
    validate(ENTRY)
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    # Write directly to the final path (no temp file), then pin the
    # mode so the gate reads it regardless of the process umask.
    path.write_text(ENTRY + "\n", encoding="utf-8")
    path.chmod(0o644)
    print(ENTRY)


if __name__ == "__main__":
    main()
