"""Runs a Python solution: in its container (for aoc.py) or directly (for debugging).

A solution has an optional `parse(raw)` (default: raw text), then `part1(data)` and
`part2(data)`; `parse` is called freshly for each part. This file is self-contained,
because the container sees only `solutions/` and `languages/python/`.
"""

from __future__ import annotations

import argparse
import contextlib
import importlib.util
import pdb
import re
import sys
import time
import traceback
from pathlib import Path
from types import ModuleType
from typing import Any


def load(path: Path) -> ModuleType:
    spec = importlib.util.spec_from_file_location("solution", path)
    assert spec and spec.loader
    module = importlib.util.module_from_spec(spec)
    sys.modules["solution"] = module
    spec.loader.exec_module(module)

    return module


def solve(module: Any, raw: str, part: int) -> tuple[Any, float, float]:
    """Run one part. Returns (answer, parse_seconds, solve_seconds)."""
    func = getattr(module, f"part{part}", None)
    if func is None:
        raise SystemExit(f"error: the solution has no part{part}() function")

    parse = getattr(module, "parse", None) or (lambda s: s)
    t0 = time.perf_counter()
    data = parse(raw)
    t1 = time.perf_counter()
    answer = func(data)

    return answer, t1 - t0, time.perf_counter() - t1


def serve(path: Path, part: int) -> None:
    """Container contract: input on stdin, only the answer on stdout (your prints go to stderr)."""
    stdout = sys.stdout
    with contextlib.redirect_stdout(sys.stderr):
        answer = solve(load(path), sys.stdin.read(), part)[0]

    if answer is not None:
        print(answer, file=stdout)


def run_file(file: str, argv: list[str] | None = None, module: Any = None) -> None:
    """Entry point for `python solutions/2024/python/day05.py [--example] [--part N] [--pdb]`."""
    ap = argparse.ArgumentParser(description="Run this day's solution on this machine.")
    ap.add_argument("-e", "--example", action="store_true", help="use dayXX_example.txt")
    ap.add_argument("-p", "--part", type=int, choices=(1, 2), help="run only this part")
    ap.add_argument("--pdb", action="store_true", help="open pdb post-mortem on an exception")
    args = ap.parse_args(argv)

    path = Path(file).resolve()
    year, day = path.parents[1].name, path.stem
    if path.parent.name != "python" or not year.isdigit() or not re.fullmatch(r"day\d{2}", day):
        raise SystemExit(f"error: cannot infer year/day from '{file}'. Expected solutions/<year>/python/dayXX.py.")

    name = f"inputs/{year}/{day}{'_example' if args.example else ''}.txt"
    source = path.parents[3] / name
    raw = source.read_text() if source.exists() else ""
    if not raw.strip():
        raise SystemExit(f"error: {name} is missing or empty. Fetch it with: python aoc.py --new {int(day[3:])} {year}")

    module = module or sys.modules["__main__"]  # the running file itself, no double import
    print(f"AoC {year} day {day[3:]} ({'example' if args.example else 'real input'})")
    for part in (args.part,) if args.part else (1, 2):
        try:
            answer, parse_t, solve_t = solve(module, raw, part)

        except Exception:
            if not args.pdb:
                raise

            traceback.print_exc()
            pdb.post_mortem()
            raise SystemExit(1) from None

        if answer is None:
            print(f"Part {part}: (not implemented - part{part}() returned None)")
        else:
            print(f"Part {part}: {answer}    [parse {parse_t * 1e3:.2f} ms, solve {solve_t * 1e3:.2f} ms]")


if __name__ == "__main__":  # how the container calls it: runner.py <solution> <part>
    serve(Path(sys.argv[1]), int(sys.argv[2]))
