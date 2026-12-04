"""Advent of Code 2026, day 2 - https://adventofcode.com/2026/day/2
Nik Česenj Vodovnik
"""

import sys
from pathlib import Path
from itertools import pairwise

# Boilerplate: lets `python solutions/2026/python/day02.py` find `languages`.
sys.path.insert(0, str(Path(__file__).resolve().parents[3]))

from languages.python.runner import run_file  # noqa: E402
from languages.python.utils import lines, counter, ints, grid  # noqa: E402,F401

ORDER = "roygbv"


def parse(data: str):
    return data.strip()


# Helper methods


# Solutions
def part1(data) -> int | str:
    idx = {color: i for i, color in enumerate(ORDER)}

    return sum((idx[b] - idx[a] - 1) % 6 + 1 for a, b in pairwise("r" + data))


def part2(data) -> int | str:
    best_option = next((i for i, color in enumerate(ORDER) if i and color in data), 6)

    return 6 * len(data) - (6 - best_option)


if __name__ == "__main__":
    run_file(__file__)  # flags: --example, --part 1|2, --pdb
