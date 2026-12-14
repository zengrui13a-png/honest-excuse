#!/usr/bin/env python3
"""The Honest Excuse -- a one-line honest excuse for make.fun.

Speaks the make.fun boot protocol v1: prints exactly one JSON object,
{"content": "..."}, on stdout, then exits 0. Reads and ignores the
request JSON on stdin.
"""

import json
import sys

LINE = (
    "Sorry it's late: I replied to your Tuesday 9:03 email about it "
    "within four minutes, and my brain filed that prompt reply as progress."
)


def main() -> int:
    # Drain and ignore the boot request, if any.
    try:
        sys.stdin.read()
    except Exception:
        pass
    sys.stdout.write(json.dumps({"content": LINE}) + "\n")
    sys.stdout.flush()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
