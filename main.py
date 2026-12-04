"""The Router's Alibi.

A tiny entry that writes one fixed excuse for a router dropping a
promotion call: the microwave yelled louder than the router at
2.4 GHz, so the router panicked and hid.

The program resolves its output directory from the
MAKEFUN_OUTPUT_DIR environment variable (default /output), checks
the entry text against the competition gate before writing
anything, writes entry.txt, and prints a short summary.
"""

import os
import sys
from pathlib import Path

ENTRY_TEXT = (
    "You were mid-sentence on your promotion call when I dropped you: "
    "the microwave yelled louder than me at 2.4 GHz, so I panicked and hid."
)

MIN_LENGTH = 1
MAX_LENGTH = 140


def check_gate(text):
    """Validate one entry line against the competition gate.

    Returns a list of problems; an empty list means the text passes.
    The gate is: 1 to 140 characters, a single line, valid UTF-8,
    and not whitespace only.
    """
    problems = []
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        problems.append("text is not valid UTF-8")
    if not MIN_LENGTH <= len(text) <= MAX_LENGTH:
        problems.append(
            "text must be 1 to 140 characters, got %d" % len(text)
        )
    if "\n" in text or "\r" in text:
        problems.append("text must be a single line")
    if not text.strip():
        problems.append("text must not be whitespace only")
    return problems


def resolve_output_dir():
    """Return the output directory from MAKEFUN_OUTPUT_DIR."""
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return Path(raw)


def write_entry(output_dir, text):
    """Write the entry text to entry.txt inside output_dir."""
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    target.write_text(text, encoding="utf-8")
    return target


def main():
    """Self-check the gate, write entry.txt, print a short summary."""
    problems = check_gate(ENTRY_TEXT)
    if problems:
        for problem in problems:
            print("gate failed: %s" % problem, file=sys.stderr)
        return 1
    output_dir = resolve_output_dir()
    target = write_entry(output_dir, ENTRY_TEXT)
    print("wrote %s (%d characters)" % (target, len(ENTRY_TEXT)))
    print(ENTRY_TEXT)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
