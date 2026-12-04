#!/usr/bin/env python3
"""Exit code 0 if the Python solution solves the whole day, 3 if a part is still missing.

    python ci/check_complete.py DAY YEAR
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from lib.errors import AocError  # noqa: E402
from lib.ports import is_complete  # noqa: E402

day, year = map(int, sys.argv[1:3])
try:
    complete = is_complete(year, day)

except AocError as e:
    sys.exit(f"error: {e}")

print("complete" if complete else "incomplete: a part gives no answer yet")
sys.exit(0 if complete else 3)
