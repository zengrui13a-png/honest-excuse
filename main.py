#!/usr/bin/env python3
"""Entry program for the Honest Excuse bounty on make.fun.

The harness sends a boot request as JSON on stdin. This program
discards that request and answers with a single JSON object whose
"content" field holds the excuse line, then exits successfully.
"""

import json
import sys

EXCUSE = (
    "Sorry it's late: I replied to your Tuesday 9:03 email about it "
    "within four minutes, and my brain filed that prompt reply as progress."
)


def drain_stdin() -> None:
    """Read and discard the boot request; the answer never depends on it."""
    try:
        sys.stdin.buffer.read()
    except OSError:
        pass


def emit() -> None:
    payload = json.dumps({"content": EXCUSE}, ensure_ascii=False)
    sys.stdout.write(payload + "\n")
    sys.stdout.flush()


def run() -> int:
    drain_stdin()
    emit()
    return 0


if __name__ == "__main__":
    raise SystemExit(run())
