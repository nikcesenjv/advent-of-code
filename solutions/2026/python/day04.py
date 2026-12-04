"""Advent of Code 2026, day 4 - https://adventofcode.com/2026/day/4
Nik Česenj Vodovnik
"""

import sys
from pathlib import Path

# Boilerplate: lets `python solutions/2026/python/day04.py` find `languages`.
sys.path.insert(0, str(Path(__file__).resolve().parents[3]))

from languages.python.runner import run_file  # noqa: E402
from languages.python.utils import lines, ints, grid  # noqa: E402,F401


def parse(data: str):
    return lines(data)


def fits(barcode: str, period: int) -> bool:
    return all(
        len(set(barcode[start::period]) - {"?"}) <= 1
        for start in range(period)
    )


def shortest_period(barcode: str) -> int:
    return next(p for p in range(1, len(barcode) + 1) if fits(barcode, p))


def part1(data) -> int | str:
    return sum(shortest_period(barcode) for barcode in data)


def part2(data) -> int | str:
    return shortest_period("".join(data))


if __name__ == "__main__":
    run_file(__file__)  # flags: --example, --part 1|2, --pdb
