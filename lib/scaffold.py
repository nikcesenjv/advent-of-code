"""Create the files for a puzzle day: solution stub, input, example."""

from __future__ import annotations

import html
import re
from collections.abc import Callable
from pathlib import Path
from string import Template

from .client import AocClient
from .errors import AocError
from .paths import ROOT, input_path, solution_path

SOLUTION_TEMPLATE = Template('''\
"""Advent of Code $year, day $day - $url"""
import sys
from pathlib import Path

# Boilerplate: lets `python solutions/$year/day$day2.py` find `lib`.
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from lib.runner import run_file  # noqa: E402
from lib.utils import lines, ints, grid  # noqa: E402,F401


def parse(data: str):
    return data.strip().splitlines()


def part1(data) -> int | str:
    pass


def part2(data) -> int | str:
    pass


if __name__ == "__main__":
    run_file(__file__)  # flags: --example, --part 1|2, --pdb
''')


def puzzle_url(year: int, day: int) -> str:
    return f"https://adventofcode.com/{year}/day/{day}"


def create_solution(year: int, day: int, root: Path = ROOT) -> tuple[Path, bool]:
    """Write the stub unless the file exists. Returns (path, created)."""
    path = solution_path(year, day, root)
    if path.exists():
        return path, False

    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        SOLUTION_TEMPLATE.substitute(
            year=year, day=day, day2=f"{day:02d}", url=puzzle_url(year, day)))

    return path, True


def ensure_input(
    get_client: Callable[[], AocClient],
    year: int,
    day: int,
    force: bool = False,
    root: Path = ROOT) -> tuple[Path, bool]:

    """Download the input only if it is not cached (or `force`). Returns (path, downloaded)."""
    path = input_path(year, day, root=root)
    if path.exists() and not force:
        return path, False

    text = get_client().fetch_input(year, day)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text)

    return path, True


def extract_example(page: str) -> str | None:
    """Text of the first `<pre><code>` block of the puzzle page, if any."""
    m = re.search(r"<pre><code>(.*?)</code></pre>", page, re.DOTALL)
    if not m:
        return None

    text = html.unescape(re.sub(r"<[^>]+>", "", m.group(1)))
    return text.strip("\n") + "\n" if text.strip() else None


def ensure_example(get_client: Callable[[], AocClient], year: int, day: int, root: Path = ROOT) -> tuple[Path, str]:
    """Fill the example file if missing/empty.

    Returns (path, status) where status is 'cached', 'extracted' or 'empty'.
    A failed fetch is not fatal: an empty file is created for manual pasting.
    """
    path = input_path(year, day, example=True, root=root)
    if path.exists() and path.read_text().strip():
        return path, "cached"

    path.parent.mkdir(parents=True, exist_ok=True)

    example = None
    try:
        example = extract_example(get_client().fetch_description(year, day))

    except AocError:
        pass

    if example is None:
        path.touch()
        return path, "empty"

    path.write_text(example)
    return path, "extracted"
