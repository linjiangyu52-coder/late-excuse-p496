#!/usr/bin/env python3
"""Entry for make.fun: One Line: The Funniest Excuse for Being Late to Work.

The whole entry is a single line of at most 160 characters. Running this
script validates that constraint and writes the line to /output/entry.txt,
where the competition harness picks it up.
"""

from pathlib import Path

MAX_CHARS = 160
OUTPUT_PATH = Path("/output/entry.txt")

# The excuse: modern-home absurdity with the punchline saved for the end --
# the "suspicious person" the doorbell camera flagged was the narrator.
EXCUSE = (
    "Sorry I'm late — my doorbell camera flagged me as a suspicious "
    "person leaving my own house, so I stayed inside until the suspect, "
    "me, had left the area."
)


def validate(line: str) -> None:
    """Fail loudly if the entry breaks the one-line / length rules."""
    if not line.strip():
        raise ValueError("entry must not be empty")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} characters, limit is {MAX_CHARS}")


def main() -> None:
    validate(EXCUSE)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    # Write via a temp file in the same directory, then rename, so the
    # harness never sees a half-written entry.
    tmp_path = OUTPUT_PATH.with_suffix(".tmp")
    tmp_path.write_text(EXCUSE + "\n", encoding="utf-8")
    tmp_path.replace(OUTPUT_PATH)
    print(EXCUSE)
    print(f"({len(EXCUSE)}/{MAX_CHARS} characters, written to {OUTPUT_PATH})")


if __name__ == "__main__":
    main()
