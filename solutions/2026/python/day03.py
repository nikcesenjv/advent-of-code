"""Advent of Code 2026, day 3 - https://adventofcode.com/2026/day/3
Nik Česenj Vodovnik
"""

import sys
from pathlib import Path

# Boilerplate: lets `python solutions/2026/python/day03.py` find `languages`.
sys.path.insert(0, str(Path(__file__).resolve().parents[3]))

from languages.python.runner import run_file  # noqa: E402
from languages.python.utils import lines, ints, grid  # noqa: E402,F401


def parse(data: str):
    return [int(row.replace("#", "1").replace(".", "0")[::-1], 2) for row in lines(data)]


def part1(data) -> int | str:
    total = 0
    for top, upper in enumerate(data):
        for side, lower in enumerate(data[top + 1:], start=1):
            both = upper & lower
            total += (both & (both >> side)).bit_count()

    return total


def part2(data) -> int | str:
    trees = {complex(col, row)
             for row, mask in enumerate(data)
             for col in range(mask.bit_length()) if mask >> col & 1}

    total = 0
    for a in trees:
        for b in trees:
            if a != b:
                side = (b - a) * 1j
                total += b + side in trees and a + side in trees

    return total // 4


if __name__ == "__main__":
    run_file(__file__)  # flags: --example, --part 1|2, --pdb
