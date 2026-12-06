"""Advent of Code 2015, day 2 - https://adventofcode.com/2015/day/2
Nik Česenj Vodovnik
"""

import sys
from pathlib import Path

# Boilerplate: lets `python solutions/2015/python/day02.py` find `languages`.
sys.path.insert(0, str(Path(__file__).resolve().parents[3]))

from languages.python.runner import run_file  # noqa: E402
from languages.python.utils import lines, ints, grid  # noqa: E402,F401


def parse(data: str):
    return [tuple(ints(line)) for line in lines(data)]


# Helper methods
def area(measures: tuple) -> int:
    x, y, z = measures
    return 2 * sum((sides := (x * y, x * z, y * z))) + min(sides)


def ribbon(measures: tuple) -> int:
    x, y, z = sorted(measures)
    return 2 * (x + y) + x * y * z


# Solutions
def part1(data) -> int | str:
    return sum(area(measures) for measures in data)


def part2(data) -> int | str:
    return sum(ribbon(measures) for measures in data)


if __name__ == "__main__":
    run_file(__file__)  # flags: --example, --part 1|2, --pdb
