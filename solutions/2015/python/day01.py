"""Advent of Code 2015, day 1 - https://adventofcode.com/2015/day/1
Nik Česenj Vodovnik
"""

import sys
from pathlib import Path

# Boilerplate: lets `python solutions/2015/python/day01.py` find `languages`.
sys.path.insert(0, str(Path(__file__).resolve().parents[3]))

from languages.python.runner import run_file  # noqa: E402
from languages.python.utils import lines, ints, grid  # noqa: E402,F401

RULES = {"(": 1, ")": -1}


def parse(data: str):
    return data.strip()


# Helper methods


# Solutions
def part1(data) -> int | str:
    return sum([RULES[command] for command in data])


def part2(data) -> int | str:
    floor = 0

    for position, char in enumerate(data, start=1):
        floor += RULES[char]

        if floor < 0:
            return position

    raise ValueError


if __name__ == "__main__":
    run_file(__file__)  # flags: --example, --part 1|2, --pdb
