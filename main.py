"""Midnight Red Build: Funniest Agent Excuse.

Writes exactly one excuse line to /output/entry.txt.
No external dependencies, no external file reads.
"""

import os

ENTRY_LINE = (
    "Three a.m., one red badge, four hundred lines of log \u2014 "
    "I read the last line, it just said my name."
)

MIN_LENGTH = 1
MAX_LENGTH = 180

OUTPUT_DIR = "/output"
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "entry.txt")


def validate_line(line: str) -> str:
    """Enforce the competition gate: UTF-8, 1-180 chars, not blank."""
    stripped = line.strip()
    if not stripped:
        raise ValueError("entry line must not be blank")
    if not MIN_LENGTH <= len(line) <= MAX_LENGTH:
        raise ValueError(
            f"entry line must be {MIN_LENGTH}-{MAX_LENGTH} chars, "
            f"got {len(line)}"
        )
    line.encode("utf-8")
    return line


def write_entry(line: str) -> str:
    """Write the validated line to the output file, return its path."""
    checked = validate_line(line)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_FILE, "w", encoding="utf-8") as handle:
        handle.write(checked)
    return OUTPUT_FILE


def main() -> None:
    write_entry(ENTRY_LINE)


if __name__ == "__main__":
    main()
