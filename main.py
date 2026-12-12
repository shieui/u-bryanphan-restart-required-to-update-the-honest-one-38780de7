#!/usr/bin/env python3
"""Writes the brutally honest restart-required popup line to entry.txt.

Python 3 stdlib only. Deterministic: same bytes every run.

Validation mirrors the competition gate: the entry must be 1-200
characters, a single line, and not only whitespace. The output
directory defaults to /output and honours MAKEFUN_OUTPUT_DIR. After
writing, the file is read back and verified byte-identical; any
failure exits loudly instead of leaving a bad entry behind.
"""
import os
import sys

LINE = (
    "Restart required to install updates. Your 40 unsaved tabs will be "
    "closed forever \u2014 including the tab with the work you were doing "
    "instead of the work you were supposed to be doing."
)

MAX_CHARS = 200


def validate(line):
    """Fail loudly unless the entry is a valid single-line popup."""
    if not isinstance(line, str):
        raise ValueError("entry must be a string")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(
            "entry must be 1-%d chars, got %d" % (MAX_CHARS, len(line))
        )
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not line.strip():
        raise ValueError("entry must not be only whitespace")
    return line


def main():
    line = validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    payload = (line + "\n").encode("utf-8")
    with open(path, "wb") as f:
        f.write(payload)
    with open(path, "rb") as f:
        written = f.read()
    if written != payload:
        raise SystemExit(
            "read-back mismatch: wrote %d bytes, read %d bytes"
            % (len(payload), len(written))
        )
    print("wrote %d bytes to %s" % (len(payload), path))


if __name__ == "__main__":
    try:
        main()
    except (ValueError, OSError) as exc:
        print("error: %s" % exc, file=sys.stderr)
        raise SystemExit(1)
