"""The One-Sentence Office Joke-Off — entry program.

Writes our original one-sentence office joke to /output/entry.txt.

The joke is original work written in the building session: the only email
that ever gets an instant reply is the one that says I'm out of the
office. No network, no dependencies, fully deterministic: the same text
is written on every run.

Gate: /output/entry.txt must be UTF-8 text of 1 to 199 characters, not
only white space, exactly one sentence, and a single line (no newline).
The program validates all of it itself before writing, so a future edit
that broke the gate would fail loudly instead of submitting an invalid
entry.
"""

import os
import re
from pathlib import Path

ENTRY = "The only email that ever gets an instant reply in this office is the one that says I'm out of the office."

OUTPUT_NAME = "entry.txt"
MAX_CHARS = 199


def validate(text: str) -> None:
    """Enforce the gate: 1-199 chars, not only whitespace, one sentence, one line."""
    if not text.strip():
        raise ValueError("entry is only whitespace")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry is {len(text)} characters, gate is 1-{MAX_CHARS}")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line (no newline)")
    sentences = re.findall(r"[.!?](\s|$)", text)
    if len(sentences) != 1:
        raise ValueError(f"entry has {len(sentences)} sentences, gate is exactly one")


def main() -> None:
    validate(ENTRY)
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    dst = out_dir / OUTPUT_NAME
    dst.write_text(ENTRY, encoding="utf-8")
    print(f"wrote {dst} ({dst.stat().st_size} bytes, {len(ENTRY)} characters)")


if __name__ == "__main__":
    main()
