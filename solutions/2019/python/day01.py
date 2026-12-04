"""Advent of Code 2019, day 1 - https://adventofcode.com/2019/day/1
Nik Česenj Vodovnik
"""

import sys
from pathlib import Path

# Boilerplate: lets `python solutions/2019/python/day01.py` find `languages`.
sys.path.insert(0, str(Path(__file__).resolve().parents[3]))

from languages.python.runner import run_file  # noqa: E402
from languages.python.utils import lines, ints, grid  # noqa: E402,F401


def parse(data: str):
    return ints(data)


# Helpers
def calculate_fuel(num: int) -> int:
    return num // 3 - 2


def calculate_fuel_total(num: int) -> int:
    if (calculated := calculate_fuel(num)) <= 0:
        return 0

    return calculated + calculate_fuel_total(calculated)


# Solutions
def part1(data) -> int | str:
    return sum(calculate_fuel(fuel) for fuel in data)


def part2(data) -> int | str:
    return sum(calculate_fuel_total(fuel) for fuel in data)


if __name__ == "__main__":
    run_file(__file__)  # flags: --example, --part 1|2, --pdb
