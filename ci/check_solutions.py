#!/usr/bin/env python3
"""Compile every solution in its language's container; nothing is executed.

No puzzle input is needed. Run: `python ci/check_solutions.py [LANG ...]`
(default: all languages).
"""

import subprocess
import sys
from dataclasses import replace
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from lib.registry import CHOICES, get_language  # noqa: E402
from lib.runner import WORKDIR, build_script, docker_command, ensure_image  # noqa: E402

checked, failed = 0, []
for language in map(get_language, sys.argv[1:] or CHOICES):
    command = language.check or language.build
    files = sorted(ROOT.glob(f"solutions/*/{language.folder}/day*.{language.ext}"))
    if not command or not files:
        continue

    ensure_image(language)
    for path in files:
        name = path.relative_to(ROOT).as_posix()
        script = build_script(replace(language, build=command), f"{WORKDIR}/{name}", parts=())
        result = subprocess.run(docker_command(language, script), input="", capture_output=True, text=True)
        checked += 1
        if result.returncode == 0:
            print(f"ok    {name}", flush=True)
        else:
            failed.append(name)
            print(f"FAIL  {name}\n{result.stderr.strip()}", flush=True)

print(f"{checked - len(failed)} of {checked} solutions compile")
sys.exit(1 if failed else 0)
