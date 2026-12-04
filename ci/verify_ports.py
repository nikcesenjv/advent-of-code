#!/usr/bin/env python3
"""Check that ports give the same answers as the Python solution.

    python ci/verify_ports.py DAY YEAR [--lang LANG ...] [--example]

Default: every language that has a solution for the day. Exit code 0 only if all match.
"""

import argparse
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from lib.errors import AocError  # noqa: E402
from lib.ports import missing_ports, verify_ports  # noqa: E402
from lib.registry import CHOICES, PYTHON  # noqa: E402

parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
parser.add_argument("day", type=int)
parser.add_argument("year", type=int)
parser.add_argument("--lang", nargs="+", choices=[key for key in CHOICES if key != PYTHON])
parser.add_argument("--example", action="store_true", help="compare on the example input")
args = parser.parse_args()

missing = missing_ports(args.year, args.day)
keys = args.lang or [key for key in CHOICES if key != PYTHON and key not in missing]
if not keys:
    sys.exit("error: there are no ports to verify")

try:
    results = verify_ports(args.year, args.day, keys, example=args.example)

except AocError as e:
    if args.example:
        print(f"skipped: Python does not run on the example ({e})")
        sys.exit(0)

    sys.exit(f"error: {e}")

for key, problem in results.items():
    print(f"{'ok' if problem is None else 'FAIL':<6}{key}" + (f": {problem}" if problem else ""))

sys.exit(1 if any(results.values()) else 0)
