#!/usr/bin/env python3
"""Smoke test: build every language's container, scaffold a day and run it.

Works in a temporary copy with made-up input, so no real inputs, secrets or
requests to adventofcode.com are involved. Run: `python ci/smoke.py [LANG ...]`
(default: all languages).
"""

import shutil
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from lib.paths import input_path  # noqa: E402
from lib.registry import CHOICES, get_language  # noqa: E402
from lib.runner import run_day  # noqa: E402
from lib.scaffold import create_solution  # noqa: E402

keys = sys.argv[1:] or CHOICES

with tempfile.TemporaryDirectory() as tmp:
    root = Path(tmp).resolve()
    shutil.copytree(ROOT / "languages", root / "languages", ignore=shutil.ignore_patterns("__pycache__"))
    shutil.copy(ROOT / "go.mod", root)
    input_path(2015, 1, root=root).parent.mkdir(parents=True)
    input_path(2015, 1, root=root).write_text("1 2\n3\n")

    for key in keys:
        create_solution(2015, 1, root, lang=key)
        results = run_day(get_language(key), 2015, 1, root=root)
        assert results == {1: None, 2: None}, f"{key}: unexpected result {results}"

print(f"OK: {', '.join(keys)}")
