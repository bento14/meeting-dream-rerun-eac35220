#!/usr/bin/env python3
"""The Funniest One-Line Excuse for Falling Asleep in a Meeting.

One line, written to entry.txt and nothing else: no trailing
newline, no second line, no explainer. Before writing, the program
proves the line would pass the competition's own gate (UTF-8 text
of 1 to 160 characters, not only whitespace) and dies loudly
instead of shipping a line that would fail.

The excuse is an admission with a grievance: he dreamed the
decision was already made, so waking to the same slide means
sitting through the meeting a second time.
"""

import os
import sys

MAX_CHARS = 160

# Final line after the cut pass (the draft ran 171 chars, over the
# 160 gate, and the gate check below caught it): "dozed off and"
# repeated what "dreamed" says, "still on screen" was scenery, and
# "being made to sit through a rerun of this meeting" became the
# two-word punch "a meeting rerun", landed last. 102 characters.
LINE = (
    "Sorry, I dreamed we'd already decided this, so waking up to "
    "the same slide feels like a meeting rerun."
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
