#!/usr/bin/env python3
"""Copy the ports written in another checkout into this one, keeping only verified ones.

    python ci/collect_ports.py SOURCE DAY YEAR LANG ...

Exit code 0 if at least one port passed.
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from lib.errors import AocError  # noqa: E402
from lib.ports import collect_ports  # noqa: E402

source, day, year, *keys = sys.argv[1:]
try:
    results = collect_ports(Path(source).resolve(), int(year), int(day), keys)

except AocError as e:
    sys.exit(f"error: {e}")

for key, problem in results.items():
    print(f"- {'ok' if problem is None else 'FAIL'} `{key}`" + (f": {problem}" if problem else ""))

sys.exit(0 if None in results.values() else 1)
