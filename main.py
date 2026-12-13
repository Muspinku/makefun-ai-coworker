#!/usr/bin/env python3
"""Write the AI Coworker one-liner entry to entry.txt.

The entry is a single 90-character line. It is written as UTF-8
with no trailing newline, so the file content is exactly the line
that was judged, byte for byte.
"""

import os
import sys
from pathlib import Path

ENTRY = (
    "My AI coworker sends my desk plant 17 updates a day "
    "on my mistakes; the plant is thriving."
)

MIN_LENGTH = 1
MAX_LENGTH = 120
EXPECTED_LENGTH = 90
OUTPUT_FILENAME = "entry.txt"
OUTPUT_ENV_VAR = "MAKEFUN_OUTPUT_DIR"
DEFAULT_OUTPUT_DIR = Path("/output")

REQUIRED_BEATS = (
    "AI coworker",
    "desk plant",
    "17",
    "mistakes",
    "thriving",
)
REQUIRED_ENDING = "thriving."


def validate_entry(entry):
    """Raise ValueError unless *entry* satisfies every entry rule."""
    if not entry:
        raise ValueError("entry must not be empty")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line without newline characters")
    if not MIN_LENGTH <= len(entry) <= MAX_LENGTH:
        raise ValueError(
            f"entry length {len(entry)} is outside {MIN_LENGTH}-{MAX_LENGTH} characters"
        )
    for beat in REQUIRED_BEATS:
        if beat not in entry:
            raise ValueError(f"entry is missing the required beat: {beat!r}")
    if not entry.endswith(REQUIRED_ENDING):
        raise ValueError(f"entry must end with {REQUIRED_ENDING!r}")
    if len(entry) != EXPECTED_LENGTH:
        raise ValueError(
            f"entry must be exactly {EXPECTED_LENGTH} characters, got {len(entry)}"
        )
    return entry


def resolve_output_dir():
    """Return the output directory from the environment or the default."""
    configured = os.environ.get(OUTPUT_ENV_VAR, "").strip()
    if configured:
        return Path(configured)
    return DEFAULT_OUTPUT_DIR


def write_entry(entry, output_dir):
    """Write *entry* to entry.txt inside *output_dir* and return the path."""
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / OUTPUT_FILENAME
    output_path.write_text(entry, encoding="utf-8", newline="")
    return output_path


def count_words(entry):
    """Return how many whitespace-separated words the entry contains."""
    return len(entry.split())


def main():
    entry = validate_entry(ENTRY)
    output_path = write_entry(entry, resolve_output_dir())
    print(f"wrote {len(entry)} characters ({count_words(entry)} words) to {output_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
