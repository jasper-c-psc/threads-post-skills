#!/usr/bin/env python3
"""Check one exact Threads body against a conservative local length budget."""

import argparse
from pathlib import Path
import sys


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("path", nargs="?", type=Path, help="UTF-8 file. Defaults to stdin.")
    parser.add_argument("--attachment", action="store_true", help="Check a text attachment.")
    args = parser.parse_args()
    limit = 10_000 if args.attachment else 500

    try:
        raw = sys.stdin.buffer.read() if args.path is None else args.path.read_bytes()
        body = raw.decode("utf-8")
    except (OSError, UnicodeError) as error:
        parser.exit(2, f"Cannot read UTF-8 text: {error}\n")

    count = len(body.encode("utf-16-le")) // 2
    print(f"{count}/{limit} UTF-16 units (local estimate)")
    if not body.strip():
        print("Body is empty.", file=sys.stderr)
        return 1
    return int(count > limit)


if __name__ == "__main__":
    sys.exit(main())
