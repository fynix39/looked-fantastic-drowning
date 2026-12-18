"""Worst advice I ever actually followed, in a single line.

Writes the line to entry.txt inside MAKEFUN_OUTPUT_DIR
(falling back to /output) and echoes it to stdout.
"""

import os
from pathlib import Path

ENTRY = (
    "'Dress for the job you want.' I wore a three-piece suit on "
    "lifeguard duty; I saved nobody, but I looked fantastic drowning."
)


def check(line: str) -> None:
    """Enforce the competition gate: exactly one line, 1-140 chars.

    Checked before anything is written, so a bad edit to ENTRY fails
    loudly instead of producing an entry the grader would reject.
    """
    if not line.strip():
        raise ValueError("entry must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= 140:
        raise ValueError(f"entry must be 1-140 characters, got {len(line)}")


def main() -> None:
    check(ENTRY)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
