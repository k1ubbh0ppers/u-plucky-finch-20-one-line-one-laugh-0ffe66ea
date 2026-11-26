"""make.fun entry: One Line, One Laugh.

Emits one self-contained joke line to /output/entry.txt.
Standard library only; the line is baked into the source.
"""

import os

LINE = (
    "My fitness tracker congratulated me on 10,000 steps today. "
    "I was just looking for the TV remote."
)

MAX_CHARS = 200
DEST = "/output/entry.txt"


def word_count(line: str) -> int:
    """How many words the entry line holds."""
    return len(line.split())


def entry_bytes(line: str) -> int:
    """Byte length of the entry line as UTF-8."""
    return len(line.encode("utf-8"))


def stats(line: str) -> str:
    """Short human-readable summary of the entry line."""
    return (
        f"{len(line)} characters, {entry_bytes(line)} bytes, "
        f"{word_count(line)} words, one line"
    )


def validate(line: str) -> None:
    """Enforce the bounty gate before anything is written."""
    if not line.strip():
        raise ValueError("entry must not be empty")
    if len(line) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(line)} chars, over the {MAX_CHARS}-char limit"
        )
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")


def main() -> None:
    line = LINE
    validate(line)
    os.makedirs(os.path.dirname(DEST), exist_ok=True)
    with open(DEST, "w", encoding="utf-8") as handle:
        handle.write(line)
    print(f"wrote {stats(line)} to {DEST}")


if __name__ == "__main__":
    main()
