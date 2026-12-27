#!/usr/bin/env python3
"""The Funniest One-Line Excuse for Falling Asleep in a Meeting (v2).

One line, written to entry.txt and nothing else: no trailing
newline, no second line, no explainer. Before writing, the program
proves the line would pass the competition's own gate (UTF-8 text
of 1 to 160 characters, not only whitespace) and dies loudly
instead of shipping a line that would fail.

The excuse is a paperwork ambush: he nodded off, his snore was
misread as a yes, and the minutes have already assigned him the
consequence. No dream, no denial -- the meeting's own record is
the punchline.
"""

import os
import sys

MAX_CHARS = 160

# Second editing pass (genuine revision of the 146-char draft
# above the gate): "during the meeting" repeats the room, "in
# agreement" becomes the one-word misreading "yes", and "that I
# never volunteered for" is implied by the excuse itself. What
# survives is sleep, snore, record, consequence -- 78 characters,
# punch in the final three words. See CANDIDATES.md for the 25
# candidates, the sliced gate against v1, and the full 5-pass edit.
LINE = (
    "Sorry, I nodded off, snored yes, and the minutes say I "
    "own three action items."
)


def resolve_output_path():
    """The grader's /output, or MAKEFUN_OUTPUT_DIR when running locally."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(out_dir, "entry.txt")


def gate_failures(text):
    """Every way the line could fail the competition's gate, as messages."""
    failures = []
    if not text or not text.strip():
        failures.append("entry must not be empty or only whitespace")
    if text != text.strip():
        failures.append("entry must have no surrounding whitespace")
    if len(text) > MAX_CHARS:
        failures.append(
            "entry is %d chars, over the %d-char gate" % (len(text), MAX_CHARS)
        )
    if "\n" in text or "\r" in text:
        failures.append("entry must be exactly one line")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        failures.append("entry must be valid UTF-8 text")
    return failures


def main():
    failures = gate_failures(LINE)
    if failures:
        sys.exit("; ".join(failures))
    path = resolve_output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
