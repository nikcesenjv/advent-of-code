"""Advent of Code 2026, day 1 - https://adventofcode.com/2026/day/1
Nik Česenj Vodovnik
"""

import sys
from pathlib import Path

from collections import Counter
from math import prod

# Boilerplate: lets `python solutions/2026/python/day01.py` find `languages`.
sys.path.insert(0, str(Path(__file__).resolve().parents[3]))

from languages.python.runner import run_file  # noqa: E402
from languages.python.utils import lines, ints, counter, grid  # noqa: E402,F401


def parse(data: str):
    return counter(data)


# Helper function
def top3_product(counts: dict[int, int], most_common: bool):
    counts = sorted(counts.items(), key=lambda p: p[1], reverse=most_common)
    return prod(id_ for id_, _ in counts[:3])


def part1(data) -> int | str:
    return top3_product(data, most_common=True)


def part2(data) -> int | str:
    return top3_product(data, most_common=False)


if __name__ == "__main__":
    run_file(__file__)  # flags: --example, --part 1|2, --pdb
