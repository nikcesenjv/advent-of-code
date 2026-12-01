"""Advent of Code 2026, day 1 - https://adventofcode.com/2026/day/1"""
import sys
from pathlib import Path

from math import prod

# Boilerplate: lets `python solutions/2026/day01.py` find `lib`.
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from lib.runner import run_file  # noqa: E402
from lib.utils import lines, ints, grid  # noqa: E402,F401


def parse(data: str):
    parsed: list[int] = [int(line) for line in data.strip().splitlines()]

    counts: dict[int, int] = {}
    for code in parsed:
        counts[code] = counts.get(code, 0) + 1

    return counts


def part1(data) -> int | str:
    counts = sorted(data.items(), key=lambda p: p[1], reverse=True)
    return prod(id_ for id_, _ in counts[:3])


def part2(data) -> int | str:
    counts = sorted(data.items(), key=lambda p: p[1])
    return prod(id_ for id_, _ in counts[:3])


if __name__ == "__main__":
    run_file(__file__)  # flags: --example, --part 1|2, --pdb
