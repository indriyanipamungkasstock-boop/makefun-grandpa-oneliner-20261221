"""Grandpa's Funniest One-Liner entry for make.fun.

A grandpa texts the family group chat in all caps after hitting the
wrong button on the remote. He is not at fault. The television, in his
view, is the one that picked up a second language.
"""

import os
from pathlib import Path

# The three beats of the message, in the order grandpa typed them.
BEATS = (
    "I PRESSED THE WRONG BUTTON AND NOW THE TV IS SPEAKING SPANISH.",
    "YOUR GRANDMA SAYS IT'S MY FAULT.",
    "I SAY THE TV FINALLY LEARNED A SECOND LANGUAGE.",
)

LINE = " ".join(BEATS)

# The sealed gate allows 1 to 200 characters of UTF-8 text.
LOWER_BOUND = 1
UPPER_BOUND = 200


def check_line(text):
    """Refuse anything the gate would refuse, before writing."""
    size = len(text)
    if size < LOWER_BOUND or size > UPPER_BOUND:
        raise SystemExit(f"line is {size} chars, gate allows 1-200")
    if not text.strip():
        raise SystemExit("line is only whitespace")
    if any(ch in text for ch in ("\n", "\r")):
        raise SystemExit("line must be one single line")


def write_entry(text):
    """Write the line to the grader's output file and return its path."""
    target = Path(os.environ.get("MAKEFUN_OUTPUT", "/output/entry.txt"))
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(text, encoding="utf-8")
    return target


def verify_entry(text, path):
    """Read the file back and make sure it holds exactly the line."""
    back = path.read_text(encoding="utf-8")
    if back != text:
        raise SystemExit("written file does not match the line")


def main():
    check_line(LINE)
    path = write_entry(LINE)
    verify_entry(LINE, path)
    print(f"wrote {len(LINE)} chars to {path}")


if __name__ == "__main__":
    main()
