#!/usr/bin/env python3
"""The 5 A.M. Alarm Clock Text-Off entry.

The alarm clock texts first, before the snooze button gets a vote.
It has watched the sunrise alone too many mornings to stay polite.
"""

import os
import sys
from pathlib import Path

TEXT = (
    "Wake up. The sun filed a missing-person report "
    "and somehow I am the only witness. Coffee is not a defense."
)
LIMIT = 140


def check(text):
    """The gate wants 1 to 140 characters, ending with a period."""
    if not text.endswith("."):
        raise ValueError("the text must end with a period")
    if not 1 <= len(text) <= LIMIT:
        raise ValueError("length %d is outside the gate" % len(text))
    return text


def main(argv=None):
    args = sys.argv[1:] if argv is None else argv
    folder = Path(args[0]) if args else Path(os.getenv("OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(check(TEXT) + "\n", encoding="utf-8")
    target.chmod(0o644)
    print(TEXT)
    print("(%d of %d characters)" % (len(TEXT), LIMIT))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
