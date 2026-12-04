"""Which ports of a Python solution are missing, and do they give the same answers."""

from __future__ import annotations

import re
import subprocess
from collections.abc import Iterable
from pathlib import Path

from .errors import AocError
from .paths import ROOT
from .registry import CHOICES, PYTHON, get_language
from .runner import run_day
from .scaffold import create_solution, render_solution

PYTHON_SOLUTION = re.compile(r"solutions/(\d{4})/python/day(\d{2})\.py")


def missing_ports(year: int, day: int, root: Path = ROOT) -> list[str]:
    """Languages whose solution for this day does not exist or is still the untouched stub."""
    return [key for key in CHOICES if key != PYTHON and not is_written(key, year, day, root)]


def is_written(key: str, year: int, day: int, root: Path = ROOT) -> bool:
    path = get_language(key).solution_path(year, day, root)

    return path.exists() and code_lines(path.read_text()) != code_lines(render_solution(year, day, key))


def code_lines(source: str) -> list[str]:
    """Lines without blanks and whole-line comments, so older stubs of a template still match."""
    lines = (line.strip() for line in source.splitlines())

    return [line for line in lines if line and not line.startswith(("//", "#"))]


def days_in_paths(paths: Iterable[str]) -> list[tuple[int, int]]:
    """(year, day) of every Python solution among the paths."""
    matches = filter(None, (PYTHON_SOLUTION.fullmatch(path.strip()) for path in paths))

    return sorted({(int(m[1]), int(m[2])) for m in matches})


def changed_days(revisions: str, root: Path = ROOT) -> list[tuple[int, int]]:
    """Days whose Python solution was added or modified in a git range such as `A..B`."""
    proc = subprocess.run(
        ["git", "diff", "--name-only", "--diff-filter=AMR", revisions, "--"],
        cwd=root, capture_output=True, text=True)
    if proc.returncode != 0:
        raise AocError(f"git diff {revisions} failed: {proc.stderr.strip()}")

    return days_in_paths(proc.stdout.splitlines())


def scaffold_ports(year: int, day: int, keys: Iterable[str], root: Path = ROOT) -> list[Path]:
    """Stubs for the given languages. Needs no input and no `.env`."""
    return [create_solution(year, day, root, lang=key)[0] for key in keys]


def answers(key: str, year: int, day: int, *, example: bool = False, root: Path = ROOT) -> dict:
    return run_day(get_language(key), year, day, example=example, root=root, out=lambda _: None)


def compare(expected: dict, actual: dict) -> str | None:
    """None if both parts agree, otherwise what differs. Answers themselves are not repeated."""
    wrong = [str(part) for part in (1, 2) if expected.get(part) != actual.get(part)]

    return f"differs from Python in part {' and '.join(wrong)}" if wrong else None


def verify_ports(
    year: int, day: int, keys: Iterable[str], *, example: bool = False, root: Path = ROOT
) -> dict[str, str | None]:
    """{language: None if it matches Python, otherwise the reason}."""
    reference = answers(PYTHON, year, day, example=example, root=root)
    if all(answer is None for answer in reference.values()):
        raise AocError(f"The Python solution of {year} day {day} gives no answer to compare with.")

    results: dict[str, str | None] = {}
    for key in keys:
        try:
            results[key] = compare(reference, answers(key, year, day, example=example, root=root))

        except AocError as e:
            results[key] = str(e)

    return results
