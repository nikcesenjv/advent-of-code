---
name: port
description: Port a Python Advent of Code solution to the languages that are still missing, and verify each port against Python. Use for "/port DAY YEAR [LANG ...]".
---

# Port a Python solution

Arguments: `DAY YEAR [LANG ...]`. Without languages, port to every missing one.
Run everything from the project root, with `.venv/bin/python`.

## Steps

1. `python ci/missing_ports.py DAY YEAR` lists the missing languages (no file, or an untouched stub).
   Nothing listed: stop.
2. Read `solutions/YEAR/python/dayDD.py`.
3. For one language at a time:
   - Create the stub (an existing untouched one is kept; fill it in):
     `python -c "from lib.ports import scaffold_ports; scaffold_ports(YEAR, DAY, ['LANG'])"`
   - Read `languages/<folder>/utils.*` and one existing solution in that language for style.
   - Port `parse`, `part1`, `part2` and the helpers, using the same algorithm as Python.
   - Verify: `python ci/verify_ports.py DAY YEAR --lang LANG`
   - On failure fix and verify again, at most 3 attempts. Then delete that file and move on.
4. `python ci/verify_ports.py DAY YEAR --lang <all ported>` and `python ci/check_solutions.py <all ported>`.
5. Report which languages passed and which were given up, with the reason.

## Rules

- Only `ci/verify_ports.py` decides whether a port works. A port it has not passed is not done.
- Never edit the Python solution, the scripts in `ci/`, `lib/`, or an existing solution. If the
  Python solution looks wrong, report it.
- No hard-coded answers and no explanatory comments. Keep the template's header and section comments.
- stdout carries only the answer; debug output goes to stderr.
- Do not print the puzzle input or read `.env`. Debug with the example:
  `python aoc.py --run DAY YEAR --lang LANG --example`
- Watch integer overflow, negative division and modulo, which differ from Python.
- A missing input is fetched by the user with `python aoc.py --new DAY YEAR`.
- Do not commit or push unless asked.
- In GitHub Actions the log may be public: never print inputs or answers.
