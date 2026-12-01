"""Locate, import and run a day's solution.

Contract for `solutions/<year>/dayXX.py`: optional `parse(raw) -> data`
(default: raw text), then `part1(data)` and `part2(data)`. `parse` is called
freshly for each part, so a part may mutate its data without affecting the other.
"""

from __future__ import annotations

import argparse
import importlib.util
import pdb
import re
import sys
import time
import traceback
from collections.abc import Callable
from pathlib import Path
from types import ModuleType
from typing import Any

from .errors import AocError
from .paths import ROOT, display, input_path, solution_path


def fmt_time(seconds: float) -> str:
    if seconds < 1e-3:
        return f"{seconds * 1e6:.0f} us"

    if seconds < 1:
        return f"{seconds * 1e3:.2f} ms"

    return f"{seconds:.2f} s"


def parse_solution_path(path: str | Path) -> tuple[int, int]:
    """`.../solutions/2024/day05.py` -> (2024, 5)."""
    p = Path(path).resolve()
    m = re.fullmatch(r"day(\d{2})", p.stem)

    if not m or not p.parent.name.isdigit():
        raise AocError(f"Cannot infer year/day from '{path}'. Expected solutions/<year>/dayXX.py.")

    return int(p.parent.name), int(m.group(1))


def load_module(year: int, day: int, root: Path = ROOT) -> ModuleType:
    """Import `solutions/<year>/dayXX.py` by path."""
    path = solution_path(year, day, root)
    if not path.exists():
        raise AocError(
            f"{display(path, root)} does not exist. Create it with: "
            f"python aoc.py --new {day} {year}")

    spec = importlib.util.spec_from_file_location(f"solution_{year}_{day:02d}", path)

    assert spec and spec.loader

    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def read_input(year: int, day: int, example: bool = False, root: Path = ROOT) -> str:
    path = input_path(year, day, example, root)
    if not path.exists():
        raise AocError(
            f"{display(path, root)} not found. Fetch it with: python aoc.py --new {day} {year}")

    text = path.read_text()
    if not text.strip():
        raise AocError(
            f"{display(path, root)} is empty."
            + (" Paste the puzzle's example into it." if example else ""))

    return text


def run_part(module: Any, raw: str, part: int) -> tuple[Any, float, float]:
    """Run one part. Returns (answer, parse_seconds, solve_seconds)."""
    func: Callable | None = getattr(module, f"part{part}", None)
    if func is None:
        raise AocError(f"The solution has no part{part}() function.")

    parse: Callable = getattr(module, "parse", None) or (lambda s: s)
    t0 = time.perf_counter()
    data = parse(raw)
    t1 = time.perf_counter()
    answer = func(data)
    t2 = time.perf_counter()

    return answer, t1 - t0, t2 - t1


def run_day(
    year: int,
    day: int,
    *,
    example: bool = False,
    parts: tuple[int, ...] = (1, 2),
    post_mortem: bool = False,
    module: Any = None,
    root: Path = ROOT,
    out: Callable[[str], None] = print) -> dict[int, Any]:

    """Run the requested parts and print answers + timings. Returns {part: answer}."""
    module = module or load_module(year, day, root)
    raw = read_input(year, day, example, root)
    out(f"AoC {year} day {day:02d} ({'example' if example else 'real input'})")

    results: dict[int, Any] = {}
    for part in parts:
        try:
            answer, parse_t, solve_t = run_part(module, raw, part)
        except AocError:
            raise
        except Exception:
            if not post_mortem:
                raise
            traceback.print_exc()
            pdb.post_mortem()
            raise SystemExit(1) from None
        results[part] = answer
        if answer is None:
            out(f"Part {part}: (not implemented - part{part}() returned None)")
        else:
            out(f"Part {part}: {answer}    [parse {fmt_time(parse_t)}, solve {fmt_time(solve_t)}]")
    return results


def run_file(file: str, argv: list[str] | None = None) -> None:
    """Entry point for `python solutions/2024/day05.py [--example] [--part N] [--pdb]`."""
    ap = argparse.ArgumentParser(description="Run this day's solution.")
    ap.add_argument("-e", "--example", action="store_true", help="use dayXX_example.txt")
    ap.add_argument("-p", "--part", type=int, choices=(1, 2), help="run only this part")
    ap.add_argument("--pdb", action="store_true", help="open pdb post-mortem on an exception")
    args = ap.parse_args(argv)

    try:
        year, day = parse_solution_path(file)
        run_day(
            year,
            day,
            example=args.example,
            parts=(args.part,) if args.part else (1, 2),
            post_mortem=args.pdb,
            module=sys.modules["__main__"],  # the running file itself, no double import
        )

    except AocError as e:
        print(f"error: {e}", file=sys.stderr)
        raise SystemExit(1) from None
