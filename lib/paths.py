"""Filesystem layout. Every helper takes an optional `root` so tests can use a tmp dir."""

from __future__ import annotations

from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
STATE_DIR = ROOT / ".aoc_cache"  # throttle stamp + submission log (git-ignored)


def day_name(day: int) -> str:
    """`5` -> `'day05'`."""
    return f"day{day:02d}"


def solution_path(year: int, day: int, root: Path = ROOT) -> Path:
    return root / "solutions" / str(year) / f"{day_name(day)}.py"


def input_path(year: int, day: int, example: bool = False, root: Path = ROOT) -> Path:
    suffix = "_example" if example else ""
    return root / "inputs" / str(year) / f"{day_name(day)}{suffix}.txt"


def display(path: Path, root: Path = ROOT) -> str:
    """Path relative to the project root, for friendly output."""
    try:
        return str(path.relative_to(root))

    except ValueError:
        return str(path)
