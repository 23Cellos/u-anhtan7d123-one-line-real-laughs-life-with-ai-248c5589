"""Emit the one-line entry for One Line, Real Laughs: Life With AI Assistants."""

from pathlib import Path
import os

ENTRY = "My assistant heard my toddler's 'ba-ba' as 'buy a boat' and put it in my cart."


def main() -> None:
    if "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("Entry must be a single line.")
    if not ENTRY.strip() or ENTRY != ENTRY.strip():
        raise ValueError("Entry must contain text and have no leading or trailing whitespace.")
    if not 1 <= len(ENTRY) <= 140:
        raise ValueError("Entry must be between 1 and 140 characters.")

    output_dir = Path("/output")
    if output_dir.is_dir() and os.access(output_dir, os.W_OK):
        target = output_dir / "entry.txt"
    else:
        target = Path("entry.txt")

    try:
        target.write_text(ENTRY, encoding="utf-8")
    except OSError:
        # /output looked writable but the write failed (e.g. permissions
        # changed); fall back to ./entry.txt rather than losing the entry.
        if target == Path("entry.txt"):
            raise
        Path("entry.txt").write_text(ENTRY, encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
