"""Advent of Code 2019, day 2 - https://adventofcode.com/2019/day/2
Nik Česenj Vodovnik
"""

import sys
from pathlib import Path

from itertools import product
from operator import add, mul

# Boilerplate: lets `python solutions/2019/python/day02.py` find `languages`.
sys.path.insert(0, str(Path(__file__).resolve().parents[3]))

from languages.python.runner import run_file  # noqa: E402
from languages.python.utils import lines, ints, grid  # noqa: E402,F401

OPERATIONS = {1: add, 2: mul}
STOP = 99
TARGET = 19690720


def parse(data: str):
    return ints(data)


# Helper methods
def run(memory: list[int]) -> int:
    pointer: int = 0
    while (opcode := memory[pointer]) != STOP:
        a, b, result = memory[pointer + 1:pointer + 4]
        memory[result] = OPERATIONS[opcode](memory[a], memory[b])
        pointer += 4

    return memory[0]


def execute(program: list[int], noun: int, verb: int) -> int:
    memory = program.copy()
    memory[1], memory[2] = noun, verb
    return run(memory)


# Solutions
def part1(data) -> int | str:
    return execute(data, 12, 2)


def part2(data) -> int | str:
    for noun, verb in product(range(100), repeat=2):
        if execute(data, noun, verb) == TARGET:
            return 100 * noun + verb

    raise ValueError(f"No noun and verb produce {TARGET}")


if __name__ == "__main__":
    run_file(__file__)  # flags: --example, --part 1|2, --pdb
