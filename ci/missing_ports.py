#!/usr/bin/env python3
"""List the languages a Python solution has not been ported to yet.

    python ci/missing_ports.py DAY YEAR [--create]
    python ci/missing_ports.py --changed A..B [--create]

Prints one `YEAR DAY LANG ...` line per day with missing ports.
"""

import argparse
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from lib.errors import AocError  # noqa: E402
from lib.ports import changed_days, missing_ports, scaffold_ports  # noqa: E402
from lib.registry import PYTHON, get_language  # noqa: E402
from lib.runner import find_solution  # noqa: E402

parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
parser.add_argument("puzzle", nargs="*", type=int, metavar="N", help="DAY YEAR")
parser.add_argument("--changed", metavar="A..B", help="take the days from a git range")
parser.add_argument("--create", action="store_true", help="also write the empty stubs")
args = parser.parse_args()

if bool(args.changed) == bool(args.puzzle) or len(args.puzzle) not in (0, 2):
    parser.error("give either DAY YEAR or --changed A..B")

try:
    days = changed_days(args.changed) if args.changed else [(args.puzzle[1], args.puzzle[0])]
    for year, day in days:
        find_solution(get_language(PYTHON), year, day)
        keys = missing_ports(year, day)
        if not keys:
            continue

        if args.create:
            scaffold_ports(year, day, keys)

        print(year, day, *keys)

except AocError as e:
    sys.exit(f"error: {e}")
