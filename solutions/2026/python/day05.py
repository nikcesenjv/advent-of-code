"""Advent of Code 2026, day 5 - https://adventofcode.com/2026/day/5
Nik Česenj Vodovnik
"""

import sys
from pathlib import Path

from math import inf

# Boilerplate: lets `python solutions/2026/python/day05.py` find `languages`.
sys.path.insert(0, str(Path(__file__).resolve().parents[3]))

from languages.python.runner import run_file  # noqa: E402
from languages.python.utils import lines, ints, grid  # noqa: E402,F401


def parse(data: str):
    return data.strip()[1:-1].split("] [")


# Helper methods
def press(value: int, button: str) -> int:
    if button == "oct":
        return int(oct(value)[2:])

    if button == "bksp":
        return value // 10

    if button.startswith("*"):
        return value * int(button[1:])

    if button.startswith("/"):
        return value // int(button[1:])

    if "->" in button:
        old, new = button.split("->")
        return int(str(value).replace(old, new) or 0)

    return int(f"{value}{button}")


def reachable(buttons: list[str], presses: float = inf, limit: float = inf) -> set[int]:
    seen, frontier = {0}, {0}

    while frontier and presses > 0:
        pressed: set[int] = {press(value, button) for value in frontier for button in buttons}
        frontier = {value for value in pressed - seen if value <= limit}

        seen |= frontier
        presses -= 1

    return seen


# Solutions
def part1(data) -> int | str:
    return sum(reachable(data, 3))


def part2(data) -> int | str:
    return sum(reachable(data, limit=9999))


if __name__ == "__main__":
    run_file(__file__)  # flags: --example, --part 1|2, --pdb
