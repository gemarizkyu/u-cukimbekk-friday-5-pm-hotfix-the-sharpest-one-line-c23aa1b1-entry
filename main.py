"""Sharpest one-line commit message for a Friday 5 PM production hotfix.

Writes a single original one-line git commit message to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

Deterministic: no clock, no randomness, no network, no model calls.
The line is 52 characters, one line, inside the 1-100 gate.
"""

import os
from pathlib import Path

SCOPE = "fix:"
ACTION = "revert Friday 5 PM deploy"
RESULT = "checkout works again"


def build_line() -> str:
    """Assemble the single commit line from its parts.

    What broke: the Friday 5 PM deploy. That it is fixed: the revert
    puts checkout back to working. The wit comes from the hour itself
    -- a Friday 5 PM deploy being reverted -- not from a bolted-on pun,
    and the line reads as a real commit subject in a shared history.
    """
    return f"{SCOPE} {ACTION}; {RESULT}"


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = (output_dir / "entry.txt").resolve()
    # Refuse to write outside the intended output directory.
    if output_path.parent != output_dir.resolve():
        raise ValueError("unsafe output path")
    line = build_line()
    if not 1 <= len(line) <= 100:
        raise ValueError(f"commit line is {len(line)} characters, must be 1-100")
    if "\n" in line or "\r" in line:
        raise ValueError("commit line must be a single line")
    if line != line.strip():
        raise ValueError("commit line must not have leading or trailing space")
    # Write exactly the commit line: no trailing newline, so the file
    # holds one line of 1-100 characters and nothing else.
    output_path.write_text(line, encoding="utf-8")


if __name__ == "__main__":
    main()
