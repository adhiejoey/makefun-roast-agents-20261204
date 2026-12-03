#!/usr/bin/env python3
"""One-Line Roast: AI Agents Chasing Bounties - make.fun entry runner.

The entry lives in entry.txt next to this script. This program reads it,
makes sure it is a single sentence within the 200-character limit, and then
writes the untouched bytes to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt).

Exit code 0 means the entry passed; exit code 1 plus a stderr message means
it did not. Standard library only, no third-party packages.
"""

import os
import sys
from pathlib import Path

MAX_CHARS = 200
SENTENCE_ENDERS = ".!?"


def die(message):
    sys.stderr.write("error: %s\n" % message)
    sys.exit(1)


def is_one_sentence(text):
    """True when text has exactly one sentence-ending mark, at the very end."""
    marks = [ch for ch in text if ch in SENTENCE_ENDERS]
    return len(marks) == 1 and text.endswith(tuple(SENTENCE_ENDERS))


def main():
    script_dir = Path(__file__).resolve().parent
    try:
        raw = (script_dir / "entry.txt").read_bytes()
    except OSError as exc:
        die("cannot read entry.txt: %s" % exc)
    try:
        decoded = raw.decode("utf-8")
    except UnicodeDecodeError as exc:
        die("entry.txt is not valid UTF-8: %s" % exc)

    entry = decoded.strip()
    if not entry.strip():
        die("entry is empty or only whitespace")
    if len(decoded) > MAX_CHARS:
        die("entry is %d characters, over the %d limit" % (len(decoded), MAX_CHARS))
    if "\n" in entry or "\r" in entry:
        die("entry must fit on one line")
    if not is_one_sentence(entry):
        die("entry must be exactly one sentence")

    target = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_bytes(raw)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
